// Copyright Epic Games, Inc. All Rights Reserved.

using UnrealBuildTool;

public class RailroadGame : ModuleRules
{
	public RailroadGame(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

		PublicDependencyModuleNames.AddRange(new string[] {
			"Core",
			"CoreUObject",
			"Engine",
			"InputCore",
			"EnhancedInput",
			"AIModule",
			"StateTreeModule",
			"GameplayStateTreeModule",
			"UMG",
			"Slate"
		});

		PrivateDependencyModuleNames.AddRange(new string[] { });

		PublicIncludePaths.AddRange(new string[] {
			"RailroadGame",
			"RailroadGame/Variant_Platforming",
			"RailroadGame/Variant_Platforming/Animation",
			"RailroadGame/Variant_Combat",
			"RailroadGame/Variant_Combat/AI",
			"RailroadGame/Variant_Combat/Animation",
			"RailroadGame/Variant_Combat/Gameplay",
			"RailroadGame/Variant_Combat/Interfaces",
			"RailroadGame/Variant_Combat/UI",
			"RailroadGame/Variant_SideScrolling",
			"RailroadGame/Variant_SideScrolling/AI",
			"RailroadGame/Variant_SideScrolling/Gameplay",
			"RailroadGame/Variant_SideScrolling/Interfaces",
			"RailroadGame/Variant_SideScrolling/UI"
		});

		// Uncomment if you are using Slate UI
		// PrivateDependencyModuleNames.AddRange(new string[] { "Slate", "SlateCore" });

		// Uncomment if you are using online features
		// PrivateDependencyModuleNames.Add("OnlineSubsystem");

		// To include OnlineSubsystemSteam, add it to the plugins section in your uproject file with the Enabled attribute set to true
	}
}
