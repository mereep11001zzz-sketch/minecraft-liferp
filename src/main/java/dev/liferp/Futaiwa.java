package dev.liferp;

import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.world.level.block.SoundType;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.registries.DeferredRegister;

@Mod("liferp")
public final class Futaiwa {
    public static final Identifier ID = Identifier.fromNamespaceAndPath("liferp", "futaiwa");
    private static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks("liferp");
    static final java.util.function.Supplier<GroundBlock> GROUND = BLOCKS.registerBlock(
            "ground", GroundBlock::new, () -> net.minecraft.world.level.block.state.BlockBehaviour.Properties.of()
                    .strength(-1, 3600000).sound(SoundType.GRAVEL).dynamicShape().noOcclusion().noLootTable());

    public Futaiwa(IEventBus bus) {
        BLOCKS.register(bus);
        var generators = DeferredRegister.create(Registries.CHUNK_GENERATOR, "liferp");
        generators.register("futaiwa", () -> BasinGenerator.CODEC);
        generators.register(bus);
    }
}
