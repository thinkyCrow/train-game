/* Cost of asking the track through the contract (Train and track contract chat, 2026-12-12).
   Sixteen 100-car trains ask "what is the track like here?" for every car, once a step, three ways:
     inlined  - the track's own code compiled into the solver's loop (the best "Train uses Track
                directly" could give, and only if the track's code sat in a header)
     direct   - an ordinary call to the track's own function, as between two modules
     contract - one call through the contract for each car
     list     - one call through the contract for each train, handing over all its positions
   The track is a line of pieces with one grade, curvature and bank each, about the cheapest track there
   can be, so the cost of the call itself shows at its largest. Made-up figures; no game data.
   The answering functions are marked noinline and the build turns off the compiler's guessing of types,
   because in the real build the solver cannot see the track's code.
   Build and run: g++ -O2 -std=c++17 -fno-devirtualize-speculatively contract_call_bench.cpp -o contract_call_bench && ./contract_call_bench
   Result 2026-12-12 (a Linux VM on the user's machine, AMD Ryzen 9 9900X, g++ 11.4 -O2), after taking off the
   cost of moving the cars: inlined about 0.7 ns per car; direct call about 1.4; through the contract for
   each car about 1.8; through the contract for each train about 1.2. At 96,000 asks a second (one
   question, sixteen 100-car trains, 60 steps a second) every one of them is under 0.02% of one core.
   The contract costs about 0.4 ns a car over an ordinary call between modules, and the list form is the
   cheapest way to cross a module boundary. A real track does more work for each ask, so the call's
   share only shrinks. Not measured with the Microsoft compiler. */
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <vector>

struct RailPosition { uint32_t piece; double distance; bool facingEnd; };
struct TrackSample { double grade, curvature, verticalCurvature, bank; bool found; };
struct Piece { double length, grade, curvature, bank; };

struct IRailTrack {                       // the contract: questions only
  virtual ~IRailTrack() = default;
  virtual TrackSample SampleAt(const RailPosition& p) const = 0;
  virtual void SampleMany(const RailPosition* p, TrackSample* out, size_t n) const = 0;
};

struct LineTrack : IRailTrack {           // a track that answers it
  std::vector<Piece> pieces;
  inline TrackSample SampleDirect(const RailPosition& p) const {
    if (p.piece == 0 || p.piece > pieces.size()) return {0, 0, 0, 0, false};
    const Piece& q = pieces[p.piece - 1];
    const double s = p.facingEnd ? 1.0 : -1.0;          // answers as the vehicle faces
    return {s * q.grade, s * q.curvature, 0.0, s * q.bank, true};
  }
  __attribute__((noinline)) TrackSample SampleCall(const RailPosition& p) const { return SampleDirect(p); }
  __attribute__((noinline)) TrackSample SampleAt(const RailPosition& p) const override { return SampleDirect(p); }
  __attribute__((noinline)) void SampleMany(const RailPosition* p, TrackSample* out, size_t n) const override {
    for (size_t i = 0; i < n; ++i) out[i] = SampleDirect(p[i]);
  }
};
struct FlatTrack : IRailTrack {           // a second answerer, so the compiler cannot guess the type
  TrackSample SampleAt(const RailPosition&) const override { return {0, 0, 0, 0, true}; }
  void SampleMany(const RailPosition*, TrackSample* out, size_t n) const override {
    for (size_t i = 0; i < n; ++i) out[i] = {0, 0, 0, 0, true};
  }
};
__attribute__((noinline)) const IRailTrack* PickTrack(int which, const LineTrack* a, const FlatTrack* b) {
  return which == 0 ? static_cast<const IRailTrack*>(a) : static_cast<const IRailTrack*>(b);
}

static const int TRAINS = 16, CARS = 100, STEPS = 60 * 600;   // ten minutes of game time

static void Advance(std::vector<RailPosition>& pos, const LineTrack& t) {
  for (auto& p : pos) {
    p.distance += 0.3;                                         // about 40 mph in one step
    if (p.distance > t.pieces[p.piece - 1].length) { p.distance = 0; p.piece = p.piece % t.pieces.size() + 1; }
  }
}
static std::vector<RailPosition> Start() {
  std::vector<RailPosition> pos(TRAINS * CARS);
  for (int tr = 0; tr < TRAINS; ++tr)
    for (int c = 0; c < CARS; ++c)
      pos[tr * CARS + c] = {uint32_t((tr * 7 + c / 9) % 64 + 1), double((c * 11) % 100), (tr % 2) == 0};
  return pos;
}

int main(int argc, char**) {
  LineTrack line; FlatTrack flat;
  for (int i = 0; i < 64; ++i) line.pieces.push_back({100.0, (i % 5) * 0.5 - 1.0, (i % 3) / 46.0, (i % 4) * 0.75});
  const IRailTrack* track = PickTrack(argc > 5 ? 1 : 0, &line, &flat);
  std::vector<TrackSample> out(CARS);
  double best[5] = {1e30, 1e30, 1e30, 1e30, 1e30}; double sums[5] = {0, 0, 0, 0, 0};
  for (int rep = 0; rep < 7; ++rep) {
    for (int mode = 0; mode < 5; ++mode) {
      auto pos = Start(); double sum = 0; std::vector<double> use(pos.size(), 0.0); const size_t n = pos.size();
      auto t0 = std::chrono::steady_clock::now();
      for (int s = 0; s < STEPS; ++s) {
        Advance(pos, line);
        if (mode == 0) sum += pos[s % pos.size()].distance;      /* moving the cars alone, to subtract */
        else if (mode == 1) for (size_t i = 0; i < n; ++i) { TrackSample a = line.SampleDirect(pos[i]); use[i] = a.grade + a.bank; }
        else if (mode == 2) for (size_t i = 0; i < n; ++i) { TrackSample a = line.SampleCall(pos[i]); use[i] = a.grade + a.bank; }
        else if (mode == 3) for (size_t i = 0; i < n; ++i) { TrackSample a = track->SampleAt(pos[i]); use[i] = a.grade + a.bank; }
        else for (int tr = 0; tr < TRAINS; ++tr) {
          track->SampleMany(&pos[tr * CARS], out.data(), CARS);
          for (int c = 0; c < CARS; ++c) use[tr * CARS + c] = out[c].grade + out[c].bank;
        }
      }
      double ns = std::chrono::duration<double, std::nano>(std::chrono::steady_clock::now() - t0).count()
                  / (double(STEPS) * TRAINS * CARS);
      for (double u : use) sum += u;                           // each car's answer is used, as a solver would
      if (ns < best[mode]) best[mode] = ns;
      sums[mode] = sum;
    }
  }
  const char* name[5] = {"moving the cars alone", "inlined", "direct call", "contract, per car", "contract, per train"};
  const double asksPerSecond = double(TRAINS) * CARS * 60;     // one question, every car, every step
  std::printf("%-22s %6.2f ns per car (subtracted from the rows below)\n", name[0], best[0]);
  for (int m = 1; m < 5; ++m) {
    const double ns = best[m] - best[0];
    std::printf("%-22s %6.2f ns per car   %7.4f%% of one core at %.0f asks a second   (check %.3f)\n",
                name[m], ns, ns * asksPerSecond / 1e9 * 100.0, asksPerSecond, sums[m]);
  }
  return 0;
}
