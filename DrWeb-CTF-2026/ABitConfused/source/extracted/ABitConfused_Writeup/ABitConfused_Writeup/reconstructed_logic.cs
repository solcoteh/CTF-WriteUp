// Reconstructed core logic for ABitConfused.
// This is readable equivalent pseudocode, not a byte-for-byte decompilation.
using System;
using System.Diagnostics;
using System.Text;

public static class ReconstructedLogic
{
    // Columns: first random min/max (max exclusive), second random min/max.
    private static readonly int[,] Bounds = new int[,]
    {
        {64, 79, 64, 79},
        {112, 127, 32, 47},
        {80, 95, 112, 127},
        {96, 111, 80, 95},
        {96, 111, 32, 47},
        {112, 127, 176, 191},
        {48, 63, 16, 31},
        {80, 95, 240, 255},
        {96, 111, 128, 143},
        {48, 63, 48, 63},
        {48, 63, 64, 79},
        {80, 95, 32, 47},
        {96, 111, 64, 79},
        {80, 95, 240, 255},
        {112, 127, 144, 159},
        {48, 63, 0, 15},
        {112, 127, 80, 95},
        {80, 95, 240, 255},
        {96, 111, 176, 191},
        {64, 79, 224, 239},
        {48, 63, 0, 15},
        {112, 127, 112, 127},
        {80, 95, 240, 255},
        {96, 111, 64, 79},
        {48, 63, 0, 15},
        {48, 63, 112, 127},
        {96, 111, 224, 239},
        {96, 111, 80, 95},
        {112, 127, 64, 79},
        {80, 95, 240, 255},
        {96, 111, 32, 47},
        {80, 95, 80, 95},
        {80, 95, 64, 79},
        {80, 95, 240, 255},
        {112, 127, 112, 127},
        {64, 79, 128, 143},
        {48, 63, 64, 79},
        {48, 63, 112, 127},
        {80, 95, 240, 255},
        {48, 63, 64, 79},
        {96, 111, 32, 47},
        {48, 63, 0, 15},
        {112, 127, 80, 95},
        {48, 63, 112, 127},
        {80, 95, 240, 255},
        {48, 63, 80, 95},
        {48, 63, 16, 31},
        {48, 63, 112, 127},
        {48, 63, 48, 63},
        {48, 63, 80, 95},
        {80, 95, 240, 255},
        {48, 63, 16, 31},
        {96, 111, 224, 239},
        {80, 95, 240, 255},
        {64, 79, 64, 79},
        {48, 63, 0, 15},
        {48, 63, 112, 127},
        {112, 127, 32, 47},
        {112, 127, 80, 95},
        {80, 95, 240, 255},
        {112, 127, 48, 63},
        {48, 63, 48, 63},
        {48, 63, 96, 111},
        {96, 111, 208, 223},
        {64, 79, 80, 95},
        {96, 111, 224, 239},
        {48, 63, 112, 127},
        {48, 63, 240, 255},
        {112, 127, 208, 223},
    };

    // MethodDef #1: the first string parameter in the original signature is unused.
    public static string Decrypt(byte[] blob, string unused, int offset, int length)
    {
        string callerName = new StackTrace().GetFrame(1).GetMethod().Name;
        int hash = unchecked((int)0x811C9DC5);
        foreach (byte value in Encoding.Default.GetBytes(callerName))
            hash = unchecked((hash ^ value) * 16777619);
        hash = unchecked(hash + (hash << 13));
        hash ^= hash >> 7; // arithmetic right shift, matching CIL shr
        int start = unchecked(offset + hash);
        return Encoding.UTF8.GetString(blob, start, length);
    }

    // MethodDef #12: actual program stores 69 int[2] rows in instance field Bruh.
    public static int[][] BuildPairs()
    {
        var random = new Random();
        var pairs = new int[Bounds.GetLength(0)][];
        for (int i = 0; i < pairs.Length; i++)
        {
            pairs[i] = new int[2];
            pairs[i][0] = random.Next(Bounds[i, 0], Bounds[i, 1]);
            pairs[i][1] = random.Next(Bounds[i, 2], Bounds[i, 3]);
        }
        return pairs;
    }

    // Equivalent to the important comparisons recovered from MethodDef #8.
    public static bool Validate(string candidate, int[][] pairs)
    {
        if (candidate == null || candidate.Length != pairs.Length) return false;
        for (int i = 0; i < candidate.Length; i++)
        {
            int actualHigh = (candidate[i] >> 4) & 0x0F;
            int actualLow  = candidate[i] & 0x0F;
            int expectedHigh = (pairs[i][0] & 0xF0) >> 4;
            int expectedLow  = (pairs[i][1] >> 4) & 0x0F;
            if (actualHigh != expectedHigh || actualLow != expectedLow) return false;
        }
        return true;
    }

    // Static reconstruction: Random output is unnecessary because every range
    // stays in one 16-value bucket, so the high nibble is fixed by minValue.
    public static string RecoverWithoutRandom()
    {
        char[] result = new char[Bounds.GetLength(0)];
        for (int i = 0; i < result.Length; i++)
        {
            int high = (Bounds[i, 0] >> 4) & 0x0F;
            int low  = (Bounds[i, 2] >> 4) & 0x0F;
            result[i] = (char)((high << 4) | low);
        }
        return new string(result);
    }
}
