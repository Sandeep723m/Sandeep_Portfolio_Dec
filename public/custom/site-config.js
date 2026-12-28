// The beginner-friendly edit layer for the published WebGL front end.
// Use an absolute URL from the public/ root, such as /media/new-cover.webp.
const mediaRoot = "/media/work";

// Keep the chapter IDs, order, and count unless you edit the matching 3D scenes.
export const CHAPTERS = [
    {
      id: `origin`,
      title: `One person`,
      line: `Design engineer and marketing motion designer. Brand, product, motion and code — I do all of it.`,
    },
    { id: `memory`, title: `Design as we know it is dead`, line: `` },
    {
      id: `refraction`,
      title: `A new frame of mind`,
      line: `Every discipline, one frame.`,
    },
    {
      id: `work`,
      title: `The work`,
      line: `Staking, restaking, oracles, cross-chain. P2P.org, Kelp DAO, RedStone, LI.FI.`,
    },
    {
      id: `threshold`,
      title: `Shipped`,
      line: `Products, campaigns and launch films that grew the numbers. And sites like this one.`,
      stats: [
        [`$6B → $10B`, `TVL at P2P.org while I ran brand and product`],
        [`$990M → $2B`, `TVL at Kelp DAO`],
      ],
    },
    {
      id: `network`,
      title: `What’s next`,
      line: `Bring the idea. I’ll take it all the way to launch.`,
      stats: [
        [`130+`, `institutional clients designed for`],
        [`40+`, `networks shipped across`],
      ],
    },
  ];

// Each card takes a cover, an array of gallery images/videos, and display copy.
// Keep four cards unless you also change the world-space gallery layout.
export const PROJECTS = [
    {
      id: `p2p`,
      name: `P2P.org`,
      tag: `Brand · Product · Marketing`,
      color: `#3b7bff`,
      desc: `Brand, product and marketing for the world’s largest non-custodial staking provider. Joined at $6B TVL, left at $10B — decks, one-pagers and campaigns across 40+ networks and 130+ institutional clients.`,
      cover: { type: `image`, src: `${mediaRoot}/1-p2p/cover.webp` },
      media: [
        { type: `image`, src: `${mediaRoot}/1-p2p/cover.webp` },
        { type: `video`, src: `${mediaRoot}/1-p2p/3.webm` },
        { type: `image`, src: `${mediaRoot}/1-p2p/2.webp` },
        { type: `image`, src: `${mediaRoot}/1-p2p/4.webp` },
      ],
    },
    {
      id: `kelp`,
      name: `Kelp DAO`,
      tag: `Brand · Product · Restaking`,
      color: `#3fe0c0`,
      desc: `Brand and product design for liquid restaking. Joined at $990M TVL, grew to $2B — product UX, landing page, KUSD stablecoin, Gain Vaults and the BD collateral that took rsETH onto Aave, Morpho, Pendle and SparkLend.`,
      cover: { type: `image`, src: `${mediaRoot}/3-kelp/cover.webp` },
      media: [
        { type: `image`, src: `${mediaRoot}/3-kelp/cover.webp` },
        { type: `video`, src: `${mediaRoot}/3-kelp/4.webm` },
        { type: `image`, src: `${mediaRoot}/3-kelp/2.webp` },
        { type: `image`, src: `${mediaRoot}/3-kelp/3.webp` },
      ],
    },
    {
      id: `redstone`,
      name: `RedStone`,
      tag: `Brand · Social · Motion`,
      color: `#ff2a48`,
      desc: `End-to-end brand, social and motion design for a modular oracle network — campaign visuals, a tight social system and launch videos across the funnel.`,
      cover: { type: `video`, src: `${mediaRoot}/2-redstone/cover.webm` },
      media: [
        { type: `video`, src: `${mediaRoot}/2-redstone/cover.webm` },
        { type: `video`, src: `${mediaRoot}/2-redstone/3.webm` },
        { type: `video`, src: `${mediaRoot}/2-redstone/4.webm` },
        { type: `image`, src: `${mediaRoot}/2-redstone/2.webp` },
      ],
    },
    {
      id: `jumper`,
      name: `LI.FI · Jumper`,
      tag: `Launch films · Motion`,
      color: `#b35cff`,
      desc: `Launch films for Jumper, the cross-chain exchange by LI.FI — Jumper Advanced v2 and Base Season.`,
      cover: { type: `video`, src: `/media/jumper/advanced-v2-loop.mp4` },
      media: [
        {
          type: `video`,
          src: `/media/jumper/advanced-v2.mp4`,
          thumb: `/media/jumper/advanced-v2-loop.mp4`,
          label: `Jumper Advanced v2`,
          sound: true,
        },
        {
          type: `video`,
          src: `/media/jumper/base.mp4`,
          thumb: `/media/jumper/base-loop.mp4`,
          label: `Base Season`,
          sound: true,
        },
      ],
    },
  ];

const reviewAvatar = new URLSearchParams(globalThis.location?.search).get("avatar") === "sandeep";
export const FIGURE = { url: reviewAvatar ? "/models/Sandeep_Avatar_Web.glb" : "/models/figure.v2.glb", scale: 2 };
export const AUDIO_TRACKS = [
  "/media/audio/disrespectful.mp3",
  "/media/audio/come-n-go.mp3",
];

// Each multiplier defaults to 1. Try 0 to turn down one effect completely.
export const EFFECTS = { vapour: 1, liquid: 1, breath: 1, aura: 1, ao: 1 };
// Lower takes longer to catch up to the scroll position. Higher responds faster.
export const SCROLL_DAMPING = 2.6;
// null matches the original automatic quality. Other values: "low", "high".
export const DEFAULT_QUALITY = null;
