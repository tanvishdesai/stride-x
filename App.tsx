import React, { useEffect, useState } from "react";
import { View, Text, StyleSheet, ActivityIndicator, StatusBar } from "react-native";
import { NavigationContainer, DarkTheme } from "@react-navigation/native";
import { ConvexProvider, ConvexReactClient } from "convex/react";
import { ClerkProvider, useAuth, useUser } from "@clerk/clerk-expo";
import { ConvexProviderWithClerk } from "convex/react-clerk";
import * as SecureStore from "expo-secure-store";
import { useQuery, useMutation } from "convex/react";
import { api } from "./convex/_generated/api";
import AppNavigator from "./src/navigation/AppNavigator";
import AuthNavigator from "./src/navigation/AuthNavigator";
import MohallaSelectScreen from "./src/screens/auth/MohallaSelectScreen";
import { COLORS, FONT_SIZE, SPACING } from "./src/utils/theme";

const convexUrl = process.env.EXPO_PUBLIC_CONVEX_URL;
const clerkPublishableKey = process.env.EXPO_PUBLIC_CLERK_PUBLISHABLE_KEY;

const convex = convexUrl ? new ConvexReactClient(convexUrl) : null;

const tokenCache = {
  async getToken(key: string) {
    try {
      return await SecureStore.getItemAsync(key);
    } catch {
      await SecureStore.deleteItemAsync(key);
      return null;
    }
  },
  async saveToken(key: string, value: string) {
    try {
      return SecureStore.setItemAsync(key, value);
    } catch {
      return;
    }
  },
};

const navTheme = {
  ...DarkTheme,
  colors: {
    ...DarkTheme.colors,
    background: COLORS.background,
    card: COLORS.tabBar,
    text: COLORS.text,
    border: COLORS.border,
    primary: COLORS.primary,
  },
};

function AuthenticatedApp() {
  const { user: clerkUser } = useUser();
  const convexUser = useQuery(api.users.getCurrentUser);
  const { signOut } = useAuth();

  if (convexUser === undefined) {
    return (
      <View style={styles.loadingContainer}>
        <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
        <ActivityIndicator size="large" color={COLORS.primary} />
        <Text style={styles.loadingText}>Loading...</Text>
      </View>
    );
  }

  if (convexUser === null) {
    return <MohallaSelectScreen />;
  }

  return (
    <NavigationContainer theme={navTheme}>
      <AppNavigator
        userId={convexUser.clerkId}
        onSignOut={() => signOut()}
      />
    </NavigationContainer>
  );
}

function DevModeApp() {
  const ensureDevUser = useMutation(api.users.ensureDevUser);
  const devUser = useQuery(api.users.getDevUser);
  const [initialized, setInitialized] = useState(false);

  useEffect(() => {
    ensureDevUser().then(() => setInitialized(true));
  }, []);

  if (!initialized || devUser === undefined) {
    return (
      <View style={styles.loadingContainer}>
        <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
        <ActivityIndicator size="large" color={COLORS.primary} />
        <Text style={styles.loadingText}>Setting up dev mode...</Text>
      </View>
    );
  }

  return (
    <NavigationContainer theme={navTheme}>
      <AppNavigator userId="dev_user" />
    </NavigationContainer>
  );
}

export default function App() {
  if (!convex || !convexUrl) {
    return (
      <View style={styles.setupContainer}>
        <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
        <Text style={styles.setupTitle}>StrideX</Text>
        <Text style={styles.setupText}>Please configure Convex!</Text>
        <Text style={styles.setupSub}>
          Run `npx convex dev` to initialize the backend.
        </Text>
      </View>
    );
  }

  if (clerkPublishableKey) {
    return (
      <ClerkProvider
        publishableKey={clerkPublishableKey}
        tokenCache={tokenCache}
      >
        <ConvexProviderWithClerk client={convex} useAuth={useAuth}>
          <ClerkRoutes />
        </ConvexProviderWithClerk>
      </ClerkProvider>
    );
  }

  return (
    <ConvexProvider client={convex}>
      <DevModeApp />
    </ConvexProvider>
  );
}

function ClerkRoutes() {
  const { isSignedIn, isLoaded } = useAuth();

  if (!isLoaded) {
    return (
      <View style={styles.loadingContainer}>
        <StatusBar barStyle="light-content" backgroundColor={COLORS.background} />
        <ActivityIndicator size="large" color={COLORS.primary} />
      </View>
    );
  }

  if (!isSignedIn) {
    return (
      <NavigationContainer theme={navTheme}>
        <AuthNavigator />
      </NavigationContainer>
    );
  }

  return <AuthenticatedApp />;
}

const styles = StyleSheet.create({
  loadingContainer: {
    flex: 1,
    justifyContent: "center",
    alignItems: "center",
    backgroundColor: COLORS.background,
  },
  loadingText: {
    marginTop: SPACING.md,
    fontSize: FONT_SIZE.lg,
    color: COLORS.textSecondary,
  },
  setupContainer: {
    flex: 1,
    justifyContent: "center",
    alignItems: "center",
    backgroundColor: COLORS.background,
    paddingHorizontal: SPACING.xl,
  },
  setupTitle: {
    fontSize: FONT_SIZE.display + 8,
    fontWeight: "900",
    color: COLORS.primary,
    letterSpacing: 4,
    marginBottom: SPACING.lg,
  },
  setupText: {
    fontSize: FONT_SIZE.xl,
    fontWeight: "bold",
    color: COLORS.text,
    marginBottom: SPACING.sm,
  },
  setupSub: {
    fontSize: FONT_SIZE.md,
    color: COLORS.textSecondary,
    textAlign: "center",
  },
});
