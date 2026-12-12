# Aashok F&C Advisory — website

Source for https://aashok-fc-advisory.github.io

- Built with Jekyll and deployed by GitHub Actions (`.github/workflows/publish.yml`).
- The 100-part practitioner series lives in `_posts/`. Each article is dated one day apart at 16:30 IST, from 12 Dec 2026 to 21 Mar 2027.
- `future: false` in `_config.yml` keeps future-dated articles off the site. The workflow rebuilds daily at 16:35 IST, so each article goes live on its date automatically.
- To publish a change immediately, push to `main` or run the workflow from the Actions tab.
