# Alia Awad — Portfolio website

A responsive personal portfolio built with HTML, CSS and JavaScript for GitHub Pages.

## Files

- `index.html` — page content and structure
- `style.css` — layout, colours and responsive styling
- `script.js` — mobile navigation and current year
- `favicon.svg` — site icon

## Preview locally

Open `index.html` in a browser. For a more reliable local preview, use the Live Server extension in Visual Studio Code.

## Publish with GitHub Pages

1. In GitHub, create a **public** repository named `AliaAwad.github.io` (matching the GitHub username `AliaAwad`).
2. Upload `index.html`, `style.css`, `script.js` and `favicon.svg` to the top level of the repository. The README can also be uploaded.
3. Open the repository's **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**.
5. Select the `main` branch and `/ (root)`, then save.
6. GitHub should publish the site at `https://AliaAwad.github.io/` after the deployment completes.

GitHub Pages is available on GitHub Free for public repositories. Do not make any existing repository public just for this; create the new portfolio repository as public instead.

## Connect aliaawad.com after the site is published

First test the GitHub Pages address. When it is working, add `aliaawad.com` under **Settings → Pages → Custom domain**. Then configure the DNS records in Wix to point the domain to GitHub Pages. Do not change the Wix DNS records until the GitHub Pages site is deployed and you are ready to connect the domain. Follow GitHub's current custom-domain instructions for the exact records. GitHub Pages uses a `CNAME` file for the custom domain; that can be added during the connection step.

## Contact details and privacy

The contact section includes the LinkedIn profile, email address and phone number supplied for this portfolio. These details will be visible to anyone who visits the public website. Remove the phone link from the contact section in `index.html` before publishing if you would rather not display your phone number publicly.

## Project links included

- FindIt demo: `https://dj91a3gk7mwtg.cloudfront.net/`
- FindIt source code: `https://github.com/AliaAwad/Lost-and-Found-Class-Project`
- GitHub profile: `https://github.com/AliaAwad`

The FindIt link points to the existing project environment. Before inviting unrestricted public testing, review its access controls, add suitable abuse protections and monitor AWS usage. Use test data only.
