import java.util.*;
import java.time.LocalDate;

public class Participation {
    private final Project project;
    private final int hours;
    public Participation(Project project, int hours) {
        if (hours <= 0) throw new IllegalArgumentException("Часы должны быть положительными");
        this.project=Objects.requireNonNull(project);
        this.hours=hours;
    }
    public Project getProject() {
        return project;
    }
    public int getHours() {
        return hours;
    }
}
