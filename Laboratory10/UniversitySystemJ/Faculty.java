import java.util.*;
import java.time.LocalDate;

public class Faculty {
    private final String name;
    private final Employee dean;
    private final List<Institute> institutes = new ArrayList<>();
    public Faculty(String name, Employee dean, Institute institute) {
        if (name.isBlank()) throw new IllegalArgumentException("Укажите название");
        this.name=name;
        this.dean=Objects.requireNonNull(dean);
        addInstitute(institute);
    }
    public void addInstitute(Institute institute) {
        if (!institutes.contains(Objects.requireNonNull(institute))) institutes.add(institute);
    }
    public String getName() {
        return name;
    }
    public Employee getDean() {
        return dean;
    }
    public List<Institute> getInstitutes() {
        return List.copyOf(institutes);
    }
}
