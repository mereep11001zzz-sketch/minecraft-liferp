package dev.liferp;

import java.io.DataInputStream;
import java.io.IOException;
import java.util.Objects;

final class Basin {
    static final int WIDTH = 112, LENGTH = 128;
    private static final float[] CORNERS = load("corners.bin", WIDTH * LENGTH * 4);
    private static final float[] WATER = load("water-level.bin", (WIDTH + 1) * (LENGTH + 1));

    static float[] load(String name, int count) {
        try (var input = new DataInputStream(Objects.requireNonNull(
                Basin.class.getResourceAsStream("/assets/liferp/basin/" + name)))) {
            float[] result = new float[count];
            for (int i = 0; i < count; i++) result[i] = input.readFloat();
            if (input.read() != -1) throw new IOException("Unexpected trailing data");
            return result;
        } catch (IOException e) {
            throw new IllegalStateException(name, e);
        }
    }

    static boolean contains(int x, int z) {
        return x >= 0 && z >= 0 && x < WIDTH && z < LENGTH;
    }

    static int offset(int x, int z) { return (z * WIDTH + x) * 4; }

    static double height(int i, double u, double v) {
        return interpolate(CORNERS[i], CORNERS[i+1], CORNERS[i+2], CORNERS[i+3], u, v);
    }

    private static double interpolate(double a, double b, double c, double d, double u, double v) {
        return u >= v ? a + (b-a)*u + (d-b)*v : a + (d-c)*u + (c-a)*v;
    }

    static double water(double x, double z) {
        int cellX = (int)Math.floor(x), cellZ = (int)Math.floor(z);
        if (!contains(cellX, cellZ)) return Double.NaN;
        int i = cellZ * (WIDTH + 1) + cellX;
        return interpolate(WATER[i], WATER[i+1], WATER[i+WIDTH+1], WATER[i+WIDTH+2], x-cellX, z-cellZ);
    }

    static double max(int i) {
        return Math.max(Math.max(CORNERS[i], CORNERS[i+1]), Math.max(CORNERS[i+2], CORNERS[i+3]));
    }

    static double min(int i) {
        return Math.min(Math.min(CORNERS[i], CORNERS[i+1]), Math.min(CORNERS[i+2], CORNERS[i+3]));
    }
}
