# Gooonfothed

A Fabric mod project targeting Minecraft 1.21.11 and Java 21.

## Where to put the source code

- **Common/server + shared Java classes:** `src/main/java/`
- **Client-only Java classes:** `src/client/java/`
- **Textures, models, sounds, language files, mixin configs, and other resources:** `src/main/resources/`
- **Fabric metadata:** `src/main/resources/fabric.mod.json`

Preserve the Java package structure. For example, a class declared as `package com.example.mymod;` belongs at `src/main/java/com/example/mymod/ClassName.java`.

When importing a complete source project, copy its Java source files and resources into the matching folders. Keep its original package names, mixin configs, and assets. The mod entrypoint and `fabric.mod.json` may need to be aligned with the uploaded source; those will be checked when the source is provided.

## Build

The GitHub Actions workflow builds the project on every push and pull request. Open the repository's **Actions** tab, select the latest successful **Build mod** run, and download its artifact.

The remapped mod JAR is produced under `build/libs/`. The `-sources.jar` file is not the playable mod.

For a local build with JDK 21 and Gradle 9.9.4 installed, run:

```bash
gradle build
```

## Target versions

- Minecraft: 1.21.11
- Java: 21
- Fabric Loader: 0.20.1
- Fabric API: 0.141.7+1.21.11
- Fabric Loom: 1.20-SNAPSHOT
- Mappings: Mojang official (the maintained mapping route for 1.21.11)
