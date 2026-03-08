import React from "react";
import { createBottomTabNavigator } from "@react-navigation/bottom-tabs";
import { Ionicons } from "@expo/vector-icons";
import HomeScreen from "../screens/HomeScreen";
import DashboardScreen from "../screens/DashboardScreen";
import LeaderboardScreen from "../screens/LeaderboardScreen";
import WellnessScreen from "../screens/WellnessScreen";
import ProfileScreen from "../screens/ProfileScreen";
import { COLORS, FONT_SIZE } from "../utils/theme";
import { View, StyleSheet } from "react-native";

const Tab = createBottomTabNavigator();

const TAB_ICONS: Record<string, { active: keyof typeof Ionicons.glyphMap; inactive: keyof typeof Ionicons.glyphMap }> = {
  Home: { active: "home", inactive: "home-outline" },
  Territory: { active: "map", inactive: "map-outline" },
  Leaderboard: { active: "trophy", inactive: "trophy-outline" },
  Wellness: { active: "heart", inactive: "heart-outline" },
  Profile: { active: "person", inactive: "person-outline" },
};

function TabIcon({ name, focused }: { name: string; focused: boolean }) {
  const icons = TAB_ICONS[name];
  const iconName = focused ? icons.active : icons.inactive;
  return (
    <View style={[styles.tabIconWrap, focused && styles.tabIconWrapActive]}>
      <Ionicons
        name={iconName}
        size={22}
        color={focused ? COLORS.tabBarActive : COLORS.tabBarInactive}
      />
    </View>
  );
}

export default function AppNavigator({
  userId,
  onSignOut,
}: {
  userId: string;
  onSignOut?: () => void;
}) {
  return (
    <Tab.Navigator
      screenOptions={{
        headerShown: false,
        tabBarStyle: styles.tabBar,
        tabBarShowLabel: true,
        tabBarActiveTintColor: COLORS.tabBarActive,
        tabBarInactiveTintColor: COLORS.tabBarInactive,
        tabBarLabelStyle: styles.tabBarLabel,
      }}
    >
      <Tab.Screen
        name="Home"
        options={{
          tabBarIcon: ({ focused }) => <TabIcon name="Home" focused={focused} />,
        }}
      >
        {() => <DashboardScreen userId={userId} />}
      </Tab.Screen>

      <Tab.Screen
        name="Territory"
        options={{
          tabBarIcon: ({ focused }) => <TabIcon name="Territory" focused={focused} />,
        }}
      >
        {() => <HomeScreen userId={userId} />}
      </Tab.Screen>

      <Tab.Screen
        name="Leaderboard"
        options={{
          tabBarIcon: ({ focused }) => <TabIcon name="Leaderboard" focused={focused} />,
        }}
      >
        {() => <LeaderboardScreen userId={userId} />}
      </Tab.Screen>

      <Tab.Screen
        name="Wellness"
        options={{
          tabBarIcon: ({ focused }) => <TabIcon name="Wellness" focused={focused} />,
        }}
      >
        {() => <WellnessScreen userId={userId} />}
      </Tab.Screen>

      <Tab.Screen
        name="Profile"
        options={{
          tabBarIcon: ({ focused }) => <TabIcon name="Profile" focused={focused} />,
        }}
      >
        {() => <ProfileScreen userId={userId} onSignOut={onSignOut} />}
      </Tab.Screen>
    </Tab.Navigator>
  );
}

const styles = StyleSheet.create({
  tabBar: {
    backgroundColor: COLORS.tabBar,
    borderTopWidth: 1,
    borderTopColor: COLORS.border,
    height: 80,
    paddingBottom: 16,
    paddingTop: 8,
    elevation: 0,
  },
  tabBarLabel: {
    fontSize: FONT_SIZE.xs,
    fontWeight: "600",
    marginTop: 2,
  },
  tabIconWrap: {
    width: 36,
    height: 36,
    borderRadius: 18,
    alignItems: "center",
    justifyContent: "center",
  },
  tabIconWrapActive: {
    backgroundColor: "rgba(0, 230, 118, 0.12)",
  },
});
