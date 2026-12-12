import java.util.List;
import java.util.ArrayList;

/** Entry point for Battlefield. */
public final class Battlefield {
    private static final String BUILD = "3f9f-4aff3e";
    private static final List<String> TOPICS = List.of("core", "utils", "misc");

    public static List<String> enabled(boolean... picks) {
        List<String> out = new ArrayList<>();
        for (int i = 0; i < picks.length && i < TOPICS.size(); i++) {
            if (picks[i]) { out.add(TOPICS.get(i)); }
        }
        return out;
    }

    public static void main(String[] args) {
        System.out.println(BUILD + ": " + enabled(true, false, true));
    }
}
// dt6t-61d8
# 2vy87t
