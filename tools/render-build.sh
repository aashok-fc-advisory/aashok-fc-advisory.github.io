#!/usr/bin/env bash
# Build command for the Render static site. Publish directory: public
set -euo pipefail
export TZ=Asia/Kolkata JEKYLL_ENV=production LC_ALL=C.UTF-8
gem install --no-document bigdecimal 'jekyll:~>4.3' jekyll-feed jekyll-seo-tag jekyll-sitemap
export PATH="$(ruby -e 'print Gem.bindir'):$(ruby -e 'print Gem.user_dir')/bin:$PATH"
echo "url: \"${RENDER_EXTERNAL_URL:-https://aashok-fc-advisory.onrender.com}\"" > /tmp/_config_render.yml
jekyll build --config _config.yml,/tmp/_config_render.yml -d public
echo "Articles published: $(ls public/articles | wc -l)"
