package dev.liferp;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.IntStream;
import net.minecraft.world.phys.shapes.ArrayVoxelShape;
import net.minecraft.world.phys.shapes.BitSetDiscreteVoxelShape;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Offline equality check against the vanilla edge visitor, including order and endpoints at 1.0. */
public final class OutlineRegression {
    private static final class Reference extends ArrayVoxelShape {
        Reference(BitSetDiscreteVoxelShape bits, double[] xz, double[] y) { super(bits, xz, y, xz); }
    }

    private static List<Long> endpoints(VoxelShape shape) {
        var all = new ArrayList<Long>();
        shape.forAllEdges((x,y,z,a,b,c) -> {
            for (double coordinate : new double[]{x,y,z,a,b,c}) all.add(Double.doubleToLongBits(coordinate));
        });
        return all;
    }

    public static void main(String[] args) {
        double[] xz = IntStream.rangeClosed(0,32).mapToDouble(x -> x/32.).toArray();
        double[] y = IntStream.rangeClosed(0,256).mapToDouble(x -> x/256.).toArray();
        for (int variant=0; variant<3; variant++) {
            var bits = new BitSetDiscreteVoxelShape(32,256,32);
            for (int x=0; x<32; x++) for (int z=0; z<32; z++) {
                int height = switch (variant) {
                    case 0 -> 256;
                    case 1 -> x*8 + z%3;
                    default -> x==31 || z==31 ? 256 : 0;
                };
                for (int j=0; j<height; j++) bits.fill(x,j,z);
            }
            var actual = new GroundBlock.ColumnShape(bits);
            var expected = endpoints(new Reference(bits,xz,y));
            if (!expected.equals(endpoints(actual)) || !expected.equals(endpoints(actual)))
                throw new AssertionError("edge order or coordinate differs in fixture " + variant);
            System.out.printf("Fixture %d: %d ordered edges match on both visits%n", variant, expected.size()/6);
        }
    }
}
