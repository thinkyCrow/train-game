/* Cost of the coupler substep (Technical design, T5 part 2, 2026-12-10).
   One 100-car train for 600 s of game time at 2,400 substeps a second: the coupler forces and the
   cars' motion only, with every slower force held constant, as the solver holds them through a step.
   Build and run: gcc -O2 step_rate_bench.c -o step_rate_bench -lm && ./step_rate_bench
   Result 2026-12-10 (cloud Linux machine, gcc -O2): about 2.8 ns per car per substep; 16 such trains
   about 1.1% of one core. A bare loop: the real solver will cost more. */
#include <stdio.h>
#include <math.h>
#include <time.h>
#define N 100
int main(){
  double x[N],v[N],m[N],F[N],slow[N]; const double G=32.174,SL=4.5/12,kg=300000.0,trav=0.6,Fsol=kg*trav,KS=5.4e6*12,L0=30;
  for(int i=0;i<N;i++){m[i]=(i?31500.0:120000.0)/G;x[i]=-i*(L0+SL/2);v[i]=20;slow[i]=(i?-60.0:3000.0);}
  double c=2*0.19*sqrt(kg*m[1]/2); double dt=1.0/2400; long steps=2400L*600;
  clock_t t0=clock();
  for(long s=0;s<steps;s++){
    for(int i=0;i<N;i++)F[i]=slow[i];
    for(int i=0;i<N-1;i++){
      double u=x[i]-x[i+1]-L0, du=v[i]-v[i+1]; double a=fabs(u)-SL/2; double f=0;
      if(a>0){ f=(a<=trav?kg*a:Fsol+KS*(a-trav)); f=(u<0?-f:f)+c*du; }
      F[i]-=f;F[i+1]+=f;
    }
    for(int i=0;i<N;i++){v[i]+=F[i]/m[i]*dt;x[i]+=v[i]*dt;}
  }
  double sec=(double)(clock()-t0)/CLOCKS_PER_SEC;
  printf("%.3f s CPU for 600 s of one 100-car train at 2400 Hz: %.2f ns per car per substep; 16 trains: %.1f%% of one core (check %f)\n",sec,sec*1e9/(steps*N),sec/600*16*100,v[0]);
}
