import {__BASE_URL__, __CDN_URL__} from "@/utils/env";

export const siteConfig = {
  authors: [
    {
      name: "EvraUI",
      url: "https://x.com/evra_ui",
    },
  ],
  capeCommunityLibrary: "https://cape.so/community/library?id=51b8c55fc994d326f7dad2e4df03facc",
  cdnUrl: __CDN_URL__,
  creator: "ezhilselvan1109",
  description:
    "Beautiful, accessible React UI components built on React Aria and Tailwind CSS v4. The modern alternative to MUI, Chakra UI, and shadcn/ui for building production-ready applications.",
  figmaCommunityFile: "https://www.figma.com/community/file/1546526812159103429",
  fullName: "EvraUI v3 (Previously NextUI) - Beautiful by default, customizable by design.",
  githubRawUrl:
    "https://raw.githubusercontent.com/ezhilselvan1109/evraui/refs/heads/main/apps/docs/content/docs",
  githubRepo: "ezhilselvan1109/evraui",
  githubUrl: "https://github.com/ezhilselvan1109/evraui",
  links: {
    discord: "https://discord.gg/9b6yyZKmH4",
    github: "https://github.com/ezhilselvan1109",
    twitter: "https://x.com/evra_ui",
  },
  name: "EvraUI",
  ogImage: `/images/twitter-card.jpg`,
  ogImageNative: `/images/twitter-card-native.jpeg`,
  siteUrl: __BASE_URL__,
  supportEmail: "support@evraui.com",
};

export type SiteConfig = typeof siteConfig;
