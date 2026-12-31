import type {Metadata} from "next";

import {TrustPage} from "../components/trust-page";

export const metadata: Metadata = {
  alternates: {canonical: "/about"},
  description:
    "Learn about EvraUI, the open-source React and React Native UI library founded by Junior Garcia and backed by Y Combinator.",
  title: {absolute: "About EvraUI"},
};

export default function AboutPage() {
  return (
    <TrustPage
      description="EvraUI is an open-source UI library for building accessible, customizable web and mobile interfaces."
      title="About EvraUI"
    >
      <section>
        <h2>What EvraUI publishes</h2>
        <p>
          EvraUI provides components for React applications on the web and for React Native
          applications on mobile. The project focuses on accessible behavior, customizable
          composition, typed developer APIs, and polished defaults that teams can adapt to their own
          products. The public documentation at <a href="/">evraui.com</a> includes installation
          guides, component references, examples, theming resources, release notes, and migration
          guidance.
        </p>
      </section>
      <section>
        <h2>Open source and developer tools</h2>
        <p>
          EvraUI source code is available in the{" "}
          <a href="https://github.com/ezhilselvan1109/evraui">official GitHub repository</a>. Official
          packages include <code>@evraui/react</code>, <code>@evraui/react-mcp</code>, and{" "}
          <code>@evraui/native-mcp</code>. The official <code>evraui-cli</code> is documented in the{" "}
          <a href="/docs/react/getting-started/cli">EvraUI CLI guide</a>. Developers and coding
          agents can inspect the same public source and documentation rather than relying on an
          undocumented integration.
        </p>
      </section>
      <section>
        <h2>Company and founder</h2>
        <p>
          EvraUI is a Y Combinator S24 company founded by Junior Garcia. The library remains openly
          documented so developers can evaluate how it works, review its source, and use its
          published packages under the terms provided in the repository. For ways to reach the team,
          visit the <a href="/contact">EvraUI contact page</a>.
        </p>
      </section>
    </TrustPage>
  );
}
