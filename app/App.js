import "./global.css";
import { View, Text } from "react-native";

export default function Home() {
  return (
    <View className="flex-1 items-center justify-center bg-slate-950">
      <Text className="text-3xl font-bold text-white">AllTones</Text>

      <Text className="mt-2 text-base text-blue-400">
        NativeWind funcionando
      </Text>
    </View>
  );
}
