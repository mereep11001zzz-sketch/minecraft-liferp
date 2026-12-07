package dev.liferp;

import com.mojang.serialization.MapCodec;
import java.util.Arrays;
import java.util.concurrent.CompletableFuture;
import net.minecraft.core.BlockPos;
import net.minecraft.world.level.*;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.chunk.ChunkAccess;
import net.minecraft.world.level.chunk.ChunkGenerator;
import net.minecraft.world.level.levelgen.*;
import net.minecraft.world.level.levelgen.blending.Blender;
import net.minecraft.world.level.levelgen.flat.FlatLevelGeneratorSettings;

final class BasinGenerator extends FlatLevelSource {
    static final MapCodec<BasinGenerator> CODEC = FlatLevelGeneratorSettings.CODEC
            .fieldOf("settings").xmap(BasinGenerator::new, BasinGenerator::settings);

    BasinGenerator(FlatLevelGeneratorSettings settings) { super(settings); }
    @Override protected MapCodec<? extends ChunkGenerator> codec() { return CODEC; }

    @Override public int getBaseHeight(int x, int z, Heightmap.Types type, LevelHeightAccessor level, RandomState random) {
        return Basin.contains(x,z) ? (int)Math.ceil(Basin.max(Basin.offset(x,z))) : level.getMinY();
    }

    @Override public NoiseColumn getBaseColumn(int x, int z, LevelHeightAccessor level, RandomState random) {
        int top = getBaseHeight(x,z,Heightmap.Types.WORLD_SURFACE_WG,level,random);
        BlockState[] blocks = new BlockState[top - level.getMinY()];
        Arrays.fill(blocks, Futaiwa.GROUND.get().defaultBlockState());
        return new NoiseColumn(level.getMinY(), blocks);
    }

    @Override public CompletableFuture<ChunkAccess> fillFromNoise(Blender blender, RandomState random,
            StructureManager structures, ChunkAccess chunk) {
        int startX = chunk.getPos().getMinBlockX(), startZ = chunk.getPos().getMinBlockZ();
        if (Basin.contains(startX, startZ)) {
            var ground = Futaiwa.GROUND.get().defaultBlockState();
            var pos = new BlockPos.MutableBlockPos();
            var floor = chunk.getOrCreateHeightmapUnprimed(Heightmap.Types.OCEAN_FLOOR_WG);
            var surface = chunk.getOrCreateHeightmapUnprimed(Heightmap.Types.WORLD_SURFACE_WG);
            for (int dx = 0; dx < 16; dx++) for (int dz = 0; dz < 16; dz++) {
                int x = startX + dx, z = startZ + dz;
                int top = (int)Math.ceil(Basin.max(Basin.offset(x,z)));
                for (int y = chunk.getMinY(); y < top; y++) chunk.setBlockState(pos.set(x,y,z), ground);
                floor.update(dx, top-1, dz, ground);
                surface.update(dx, top-1, dz, ground);
            }
        }
        return CompletableFuture.completedFuture(chunk);
    }
}
