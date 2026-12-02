import { Composition } from "remotion";
import { AdFimDeAno, AdReforma } from "./Ads";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="StoryReforma" component={AdReforma} durationInFrames={390} fps={30} width={1080} height={1920} />
      <Composition id="StoryFimDeAno" component={AdFimDeAno} durationInFrames={390} fps={30} width={1080} height={1920} />
    </>
  );
};
