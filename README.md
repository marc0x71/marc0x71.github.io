# il-codice-di-marco

My personal blog about Rust, Neovim, and programming.

🌐 **Live site:** https://marc0x71.github.io

## Tech Stack

- **Generator:** [Zola](https://www.getzola.org/) v0.22
- **Theme:** Custom terminal-style with Gruvbox Material Dark
- **Hosting:** GitHub Pages
- **Comments:** Giscus
- **Analytics:** GoatCounter

## Licenses

- **Code** (theme, templates, styles): [MIT License](LICENSE)
- **Content** (blog posts, articles): [CC BY 4.0](LICENSE-CONTENT.md)

## Local Development
```bash
# Install Zola
brew install zola  # or cargo install zola

# Clone and serve
git clone https://github.com/marc0x71/marc0x71.github.io
cd marc0x71.github.io
zola serve
```

Open http://127.0.0.1:1111

### Social cards

The GitHub Pages build generates a PNG for each published article. To preview
the cards locally, install Python 3.11+, Pillow, and JetBrains Mono Bold, then run
`python3 scripts/generate-social-cards.py` from the repository root before
`zola serve`. Use `--font /path/to/JetBrainsMono-Bold.ttf` if Pillow cannot find
the installed font. Rerun the script after adding an article or editing its title.

## AI Usage Policy

Some content on this blog may be created with AI assistance (ChatGPT, Claude for example) for:
- Grammar and clarity improvements
- Translation between languages
- Brainstorming and outlining

All opinions and technical insights are my own. AI is used as a tool, not as the author.
