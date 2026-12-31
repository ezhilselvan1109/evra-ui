import {
  MCP_PACKAGE_VERSION,
  NATIVE_MCP_API_URL,
  REACT_MCP_API_URL,
  absoluteUrl,
} from "@/lib/agent-discovery";

export function getMcpServerCard(origin: string) {
  return {
    $schema: "https://modelcontextprotocol.io/schemas/server-card/draft.json",
    capabilities: {
      prompts: false,
      resources: false,
      tools: true,
    },
    description:
      "EvraUI MCP servers expose read-only EvraUI React and EvraUI Native documentation, component metadata, source references, styles, and theme variables to AI coding agents.",
    endpoint: absoluteUrl(origin, "/.well-known/mcp/server-card.json"),
    links: {
      docs: [
        absoluteUrl(origin, "/docs/react/getting-started/mcp-server"),
        absoluteUrl(origin, "/docs/native/getting-started/mcp-server"),
      ],
      npm: [
        "https://www.npmjs.com/package/@evraui/react-mcp",
        "https://www.npmjs.com/package/@evraui/native-mcp",
      ],
      serverCard: absoluteUrl(origin, "/.well-known/mcp/server-card.json"),
      source: "https://github.com/ezhilselvan1109/evraui-mcp",
    },
    notes:
      "EvraUI's supported MCP transport is stdio through the published npm packages. This well-known document is a discovery handshake for those existing servers, not a Streamable HTTP MCP endpoint.",
    serverInfo: {
      name: "EvraUI MCP",
      version: MCP_PACKAGE_VERSION,
    },
    tools: [
      {
        description: "List all available EvraUI v3 React components.",
        name: "list_components",
        package: "@evraui/react-mcp",
      },
      {
        description: "Get complete React component documentation.",
        name: "get_component_docs",
        package: "@evraui/react-mcp",
      },
      {
        description: "Get React component TypeScript source code.",
        name: "get_component_source_code",
        package: "@evraui/react-mcp",
      },
      {
        description: "Get React component CSS source styles.",
        name: "get_component_source_styles",
        package: "@evraui/react-mcp",
      },
      {
        description: "Get EvraUI React theme variables.",
        name: "get_theme_variables",
        package: "@evraui/react-mcp",
      },
      {
        description: "Browse full EvraUI React documentation.",
        name: "get_docs",
        package: "@evraui/react-mcp",
      },
      {
        description: "List all available EvraUI Native components.",
        name: "list_components",
        package: "@evraui/native-mcp",
      },
      {
        description: "Get complete Native component documentation.",
        name: "get_component_docs",
        package: "@evraui/native-mcp",
      },
      {
        description: "Get EvraUI Native theme variables.",
        name: "get_theme_variables",
        package: "@evraui/native-mcp",
      },
      {
        description: "Browse full EvraUI Native documentation.",
        name: "get_docs",
        package: "@evraui/native-mcp",
      },
    ],
    transports: [
      {
        args: ["-y", "@evraui/react-mcp@latest"],
        command: "npx",
        dataApi: REACT_MCP_API_URL,
        package: "@evraui/react-mcp",
        type: "stdio",
      },
      {
        args: ["-y", "@evraui/native-mcp@latest"],
        command: "npx",
        dataApi: NATIVE_MCP_API_URL,
        package: "@evraui/native-mcp",
        type: "stdio",
      },
    ],
  };
}
