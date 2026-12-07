import java.util.*;
import java.time.LocalDate;

public class Project {
    private final String name;
    private final LocalDate start;
    private final LocalDate end;
    public Project(String name, LocalDate start, LocalDate end) {
        if (name.isBlank() || end.isBefore(start)) throw new IllegalArgumentException("Некорректные даты или название");
        this.name=name;
        this.start=start;
        this.end=end;
    }
    public String getName() {
        return name;
    }
    public LocalDate getStart() {
        return start;
    }
    public LocalDate getEnd() {
        return end;
    }
}
