import java.util.*;
import java.time.LocalDate;

public class Course {
    private final int id;
    private final String name;
    private final float weeklyDuration;
    public Course(int id, String name, float weeklyDuration) {
        if (id <= 0 || name.isBlank() || !Float.isFinite(weeklyDuration) || weeklyDuration <= 0) throw new IllegalArgumentException("Некорректные данные курса");
        this.id=id;
        this.name=name;
        this.weeklyDuration=weeklyDuration;
    }
    public int getId() {
        return id;
    }
    public String getName() {
        return name;
    }
    public float getWeeklyDuration() {
        return weeklyDuration;
    }
}
