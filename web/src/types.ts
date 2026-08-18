export interface PluginMetadata {
  name: string;
  version: string;
  description: string;
  author: string;
  license: string;
  category: string;
  tags: string[];
  platforms: string[];
  entrypoint: string;
}

export interface Stats {
  plugins: number;
  categories: string[];
  total_releases: number;
}
