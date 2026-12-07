import java.util.*;
import java.time.LocalDate;

public class Lecturer extends ResearchAssociate {
    private final Set<Course> courses = new LinkedHashSet<>();
    public Lecturer(int ssNo, String name, String email, String fieldOfStudy, Institute institute, Course course) {
        super(ssNo,name,email,fieldOfStudy,institute);
        teachCourse(course);
    }
    public void teachCourse(Course course) {
        if (!courses.add(Objects.requireNonNull(course))) throw new IllegalArgumentException("Курс уже назначен");
    }
    public Set<Course> getCourses() {
        return Set.copyOf(courses);
    }
}
