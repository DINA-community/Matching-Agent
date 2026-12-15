# Mermaid-Diagramme

## Installation

For creating Mermaid diagram by CLI:

```
mkdir -p ~/.npm-global
npm config set prefix "$HOME/.npm-global"
echo 'export PATH="$HOME/.npm-global/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc

npm install -g @mermaid-js/mermaid-cli@11.15.0

sudo dnf install chromium

cat > ~/puppeteer-config.json <<'EOF'
{
  "executablePath": "/usr/bin/chromium-browser",
  "args": ["--no-sandbox"]
}
EOF

sudo dnf install dejavu-sans-fonts liberation-fonts google-noto-sans-fonts
sudo apt install fonts-dejavu fonts-liberation fonts-noto

npm install -g @mermaid-js/layout-elk

cat > mermaid.json <<'EOF'
{
  "theme": "neutral",
  "background": "white",
  "class": {
    "defaultRenderer": "elk"
  }
}
EOF


```

## Create Diagram

~/.npm-global/bin/mmdc -i diagramm.mmd -o diagramm.svg -p ~/puppeteer-config.json

~/.npm-global/bin/mmdc  -c ~/mermaid.json -i diagramm.mmd -o diagramm.png -p ~/puppeteer-config.json -w 1600 -H 1000