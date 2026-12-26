package com.azoolotl.gooonfothed;

import net.fabricmc.api.ModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Temporary entrypoint so the empty project can compile immediately.
 * Replace or update this class when the actual mod source is added.
 */
public final class Gooonfothed implements ModInitializer {
    public static final String MOD_ID = "gooonfothed";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    @Override
    public void onInitialize() {
        LOGGER.info("Gooonfothed initialized.");
    }
}
