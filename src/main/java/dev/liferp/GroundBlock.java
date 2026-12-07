package dev.liferp;

import com.google.common.cache.Cache;
import com.google.common.cache.CacheBuilder;
import net.minecraft.core.BlockPos;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.RenderShape;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.shapes.*;

// The visual mesh draws these same columns as triangles. Subdivisions affect only collision.
final class GroundBlock extends Block {
    static final int ACROSS = 32, UP = 256;
    private static final Cache<Long, VoxelShape> CACHE = CacheBuilder.newBuilder().maximumSize(2048).build();

    GroundBlock(Properties properties) { super(properties); }

    @Override protected RenderShape getRenderShape(BlockState state) { return RenderShape.INVISIBLE; }

    @Override protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        int x = pos.getX(), z = pos.getZ(), y = pos.getY();
        if (!Basin.contains(x, z)) return Shapes.empty();
        int i = Basin.offset(x, z);
        if (Basin.min(i) >= y + 1) return Shapes.block();
        if (Basin.max(i) <= y) return Shapes.empty();
        return CACHE.asMap().computeIfAbsent(pos.asLong(), k -> section(i, y));
    }

    private static VoxelShape section(int i, int y) {
        var bits = new BitSetDiscreteVoxelShape(ACROSS, UP, ACROSS);
        for (int x = 0; x < ACROSS; x++) {
            for (int z = 0; z < ACROSS; z++) {
                double h = Basin.height(i, (x + 0.5) / ACROSS, (z + 0.5) / ACROSS);
                int top = Math.clamp(Math.round((h - y) * UP), 0, UP);
                for (int j = 0; j < top; j++) bits.fill(x, j, z);
            }
        }
        return new ColumnShape(bits);
    }

    private static final class ColumnShape extends ArrayVoxelShape {
        private static double[] grid(int n) {
            return java.util.stream.IntStream.rangeClosed(0, n).mapToDouble(i -> (double)i / n).toArray();
        }
        private static final double[] XZ = grid(ACROSS), Y = grid(UP);
        ColumnShape(BitSetDiscreteVoxelShape bits) { super(bits, XZ, Y, XZ); }
    }
}
