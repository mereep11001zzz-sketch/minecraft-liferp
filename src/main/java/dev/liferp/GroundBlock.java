package dev.liferp;

import com.google.common.cache.Cache;
import com.google.common.cache.CacheBuilder;
import it.unimi.dsi.fastutil.ints.IntArrayList;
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

    static final class ColumnShape extends ArrayVoxelShape {
        // Immutable trial shapes. Keep only the most recently outlined one per thread.
        private record Outline(ColumnShape shape, int[] endpoints) {}
        private static final ThreadLocal<Outline> LAST = new ThreadLocal<>();
        private static final boolean UNCACHED = Boolean.getBoolean("liferp.uncachedEdges");

        private static int point(double x, double y, double z) {
            return ((int)(x * ACROSS) << 15) | ((int)(y * UP) << 6) | (int)(z * ACROSS);
        }

        @Override public void forAllEdges(Shapes.DoubleLineConsumer consumer) {
            if (UNCACHED) {
                super.forAllEdges(consumer);
                return;
            }
            var outline = LAST.get();
            if (outline == null || outline.shape() != this) {
                var points = new IntArrayList();
                super.forAllEdges((x, y, z, a, b, c) -> {
                    points.add(point(x, y, z));
                    points.add(point(a, b, c));
                });
                outline = new Outline(this, points.toIntArray());
                LAST.set(outline);
            }
            int[] points = outline.endpoints();
            for (int i = 0; i < points.length; i += 2) {
                int a = points[i], b = points[i+1];
                consumer.consume((a >>> 15)/(double)ACROSS, ((a >>> 6)&511)/(double)UP, (a&63)/(double)ACROSS,
                        (b >>> 15)/(double)ACROSS, ((b >>> 6)&511)/(double)UP, (b&63)/(double)ACROSS);
            }
        }
        private static double[] grid(int n) {
            return java.util.stream.IntStream.rangeClosed(0, n).mapToDouble(i -> (double)i / n).toArray();
        }
        private static final double[] XZ = grid(ACROSS), Y = grid(UP);
        ColumnShape(BitSetDiscreteVoxelShape bits) { super(bits, XZ, Y, XZ); }
    }
}
