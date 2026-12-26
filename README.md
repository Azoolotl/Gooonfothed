# GODFORGED

Fabric mod for Minecraft 1.21.11, Java 21.

## Source layout
- Common and server Java: `src/main/java/`
- Client Java: `src/client/java/` (or client package in main sources as declared by the mod)
- Assets and data: `src/main/resources/`

Preserve the original Java package structure and resource paths.

## Build
The GitHub Actions workflow builds on every push, pull request, or manual dispatch. Open the repository's Actions tab, choose the latest successful **Build GODFORGED** run, and download the `godforged-mod` artifact.

The playable remapped JAR is generated in `build/libs/`; do not use the sources JAR as a mod.

## Toolchain
- Minecraft 1.21.11
- Java 21
- Fabric Loader 0.20.1
- Yarn mappings 1.21.11+build.4
- Fabric API 0.141.4+1.21.11
- Fabric Loom 1.14-SNAPSHOT
