# VIZOR Windows app

This Electron desktop client opens the existing VIZOR HTTPS platform in a native Windows window. It uses the same online service and user data; it does not create a separate database.

## Build

From this folder:

```bash
npm install
npm run dist
```

The build creates:
- A Windows NSIS installer EXE.
- A portable Windows EXE.

Both are written to `desktop/dist/`. The GitHub Actions workflow builds these automatically and uploads them as an artifact.
