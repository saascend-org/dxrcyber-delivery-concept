# DXR Cyber delivery in Salesforce (concept)

Password-gated clickable mockups: Salesforce delivery back office + Client Hub, mapped to the Halo requirements.

- Content: build/src/ (local only, git-ignored): data.js (people, projects, 32 requirements), app.js (screens + demo state), style.css, page.html.
- Preview locally: python3 build/inline.py, then open build/index.plain.html.
- Publish: ./publish.sh (asks for the password, encrypts, pushes only the gate).
