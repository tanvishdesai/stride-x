import { ActionSheetIOS } from 'react-native';
import { ConvexProvider, ConvexReactClient } from "convex/react";
import HomeScreen from "./src/screens/HomeScreen";
import { View, Text, StyleSheet } from 'react-native';

const convexUrl = process.env.EXPO_PUBLIC_CONVEX_URL;

const convex = convexUrl ? new ConvexReactClient(convexUrl) : null;

export default function App() {
  if (!convex || !convexUrl) {
      return (
          <View style={styles.container}>
              <Text style={styles.text}>Please configure Convex!</Text>
              <Text style={styles.subtext}>Run `npx convex dev` to initialize the backend and generate the API.</Text>
          </View>
      );
  }

  return (
    <ConvexProvider client={convex}>
      <HomeScreen />
    </ConvexProvider>
  );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
        backgroundColor: '#fff',
    },
    text: {
        fontSize: 20,
        fontWeight: 'bold',
        marginBottom: 10,
    },
    subtext: {
        fontSize: 14,
        color: '#666',
        textAlign: 'center',
        paddingHorizontal: 20,
    }
});
