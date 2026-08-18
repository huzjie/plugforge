export interface PluginMetadata {
  name: string;
  version: string;
  description: string;
  author: string;
  license: string;
  category: string;
  tags: string[];
  platforms: string[];
  dependencies: Record<string, string>;
  entrypoint: string;
}

export interface SecurityReport {
  name: string;
  version: string;
  passed: boolean;
  severity: "none" | "info" | "low" | "medium" | "high" | "critical";
  findings: Array<{
    rule: string;
    severity: string;
    description: string;
    file: string;
    line: number;
  }>;
  cvss_score: number;
}

export interface SearchResponse {
  query: string;
  total: number;
  results: PluginMetadata[];
}
