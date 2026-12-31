<p align="center">
  <a href="https://evraui.com">
      <img 
        alt="EvraUI v3 logo" 
        width="100%" 
        src="https://heroui-assets.nyc3.cdn.digitaloceanspaces.com/docs/heroui-og_2x.jpg"
      />
  </a>
</p>
<p align="center">
  <a href="https://github.com/ezhilselvan1109/evraui/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-Apache--2.0-blue?style=flat" alt="License">
  </a>
  <a href="https://www.npmjs.com/package/@evraui/react">
    <img src="https://img.shields.io/npm/dm/@evraui/react.svg?style=flat-round" alt="npm downloads">
  </a>
</p>

## Why EvraUI?

EvraUI (previously NextUI) is a production-ready React component library that combines the accessibility rigor of [React Aria](https://react-spectrum.adobe.com/react-aria/) with the utility-first styling of [Tailwind CSS v4](https://tailwindcss.com/). It ships a clean compound component API (`Card.Header`, `Card.Content`, `Select.Item`, …), requires no `<Provider>` wrapper, and works out of the box with React 19 and Next.js.

- **Accessible by default** — Built on React Aria for WCAG-compliant keyboard, focus, and screen-reader behavior
- **Tailwind CSS v4** — Modern engine, no CSS-in-JS runtime, smaller output, faster builds
- **Compound components** — Composable API (`Card.Header`, `Card.Content`) instead of deeply nested props
- **Zero boilerplate** — No Provider wrapper needed (unlike Chakra, MUI)
- **AI-native** — MCP server, `llms.txt`, and agent skills so AI assistants understand your components
- **Battle-tested** — Previously known as NextUI, trusted by thousands of production apps

## Packages

| Package | Description |
|---|---|
| [`@evraui/react`](https://www.npmjs.com/package/@evraui/react) | Full component bundle |
| [`@evraui/styles`](https://www.npmjs.com/package/@evraui/styles) | Styles / theme only |
| Component subpaths | e.g. `@evraui/react/button`, `@evraui/react/modal` — per-component imports from the published `@evraui/react` package |

## Getting Started

Visit [evraui.com/docs/react/getting-started/quick-start](https://evraui.com/docs/react/getting-started/quick-start) to get started with EvraUI.

```bash
npm install @evraui/styles @evraui/react
```

## Who Is This For?

EvraUI is a good fit if you are building:

- **SaaS applications** — forms, tables, overlays, and notifications out of the box
- **Dashboards & admin panels** — data-dense layouts with consistent design tokens
- **E-commerce storefronts** — performant, accessible, SEO-friendly components
- **Marketing sites & landing pages** — polished UI without a heavyweight runtime
- **Any React / Next.js project** that values design quality and accessibility

## AI-Powered Development

EvraUI is built for the AI-assisted development workflow.

| Tool | What it does |
|---|---|
| **MCP Server** (`@evraui/react-mcp`) | Components that understand your theme — install the server in Cursor, Claude Code, Windsurf, or any MCP-compatible editor |
| **llms.txt** | Available at [evraui.com/llms.txt](https://evraui.com/llms.txt) — structured context for LLMs about every component |
| **AGENTS.md** | Run `npx evraui-cli@latest agents-md --react` to download React v3 documentation into your project |
| **Agent Skills** | Run `npx skills add ezhilselvan1109/evraui` to install skills for supported coding agents |

Works with **Cursor**, **Claude Code**, **Windsurf**, **GitHub Copilot**, and any tool that supports MCP or `llms.txt`.

## Compared To

| Library | How EvraUI differs |
|---|---|
| **shadcn/ui** | EvraUI is batteries-included with a consistent design system; shadcn is copy-paste-customize |
| **MUI** | EvraUI is lighter, Tailwind-native, no CSS-in-JS runtime overhead |
| **Chakra UI** | EvraUI uses React Aria (stronger a11y primitives) and Tailwind v4 (better perf) |
| **Mantine** | EvraUI has AI tooling (MCP, llms.txt), Tailwind-first styling |

## Documentation

- **Latest (v3)**: [evraui.com](https://evraui.com)
- **v2**: [v2.evraui.com](https://v2.evraui.com)

## Storybook

Visit [storybook-v3.evraui.com](https://storybook-v3.evraui.com/) to view the storybook for all components.

## Roadmap

Visit [evrauiv3.featurebase.app/roadmap](https://evrauiv3.featurebase.app/roadmap) to view the roadmap for EvraUI v3.

## Figma

Visit the [EvraUI Figma Kit (v3)](https://www.figma.com/community/file/1546526812159103429/evraui-figma-kit-v3) to view the design kit.

## Community

We're excited to see the community adopt EvraUI, raise issues, and provide feedback.
Whether it's a feature request, bug report, or a project to showcase, please get involved!

- [Discord](https://discord.gg/9b6yyZKmH4)
- [X](https://x.com/evra_ui)
- [GitHub Discussions](https://github.com/ezhilselvan1109/evraui/discussions)

## Contributing

Contributions are always welcome!

See [CONTRIBUTING.md](https://github.com/ezhilselvan1109/evraui/blob/main/CONTRIBUTING.md) for ways to get started.

Please adhere to this project's [CODE_OF_CONDUCT](https://github.com/ezhilselvan1109/evraui/blob/main/CODE_OF_CONDUCT.md).

## Attribution

EvraUI is based on [HeroUI](https://github.com/heroui-inc/heroui) (Copyright 2025 NextUI Inc.). See [NOTICE](https://github.com/ezhilselvan1109/evraui/blob/main/NOTICE) for details.

## License

[Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)
