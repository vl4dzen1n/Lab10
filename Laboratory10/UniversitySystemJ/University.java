import java.util.*;
import java.time.LocalDate;

public class University {
    private final List<Faculty> faculties = new ArrayList<>();
    private final Map<Integer, Employee> employees = new LinkedHashMap<>();
    private final Map<Integer, Course> courses = new LinkedHashMap<>();
    private final List<Project> projects = new ArrayList<>();
    public void addFaculty(Faculty faculty) {
        if (!employees.containsValue(faculty.getDean()) || faculties.stream().anyMatch(f -> f.getDean() == faculty.getDean() || f.getName().equals(faculty.getName()) || f.getInstitutes().stream().anyMatch(faculty.getInstitutes()::contains))) throw new IllegalArgumentException("Некорректный факультет или декан");
        faculties.add(faculty);
    }
    public void addEmployee(Employee employee) {
        if (employees.containsKey(employee.getSsNo())) throw new IllegalArgumentException("Социальный код уже занят");
        if (employee instanceof ResearchAssociate r && !r.getInstitutes().stream().allMatch(i -> faculties.stream().anyMatch(f -> f.getInstitutes().contains(i)))) throw new IllegalArgumentException("Кафедра не зарегистрирована");
        if (employee instanceof Lecturer l && !courses.values().containsAll(l.getCourses())) throw new IllegalArgumentException("Курс не зарегистрирован");
        employees.put(employee.getSsNo(),employee);
    }
    public void addCourse(Course course) {
        if (courses.putIfAbsent(course.getId(),course) != null) throw new IllegalArgumentException("ID курса уже занят");
    }
    public void addProject(Project project) {
        if (projects.stream().anyMatch(p -> p.getName().equals(project.getName()))) throw new IllegalArgumentException("Проект уже существует");
        projects.add(project);
    }
    public ResearchAssociate findResearcher(int ssNo) {
        Employee e=employees.get(ssNo);
        if (!(e instanceof ResearchAssociate r)) throw new IllegalArgumentException("Научный сотрудник не найден");
        return r;
    }
    public Project findProject(String name) {
        return projects.stream().filter(p -> p.getName().equals(name)).findFirst().orElseThrow(() -> new IllegalArgumentException("Проект не найден"));
    }
    public void assignProject(int ssNo, String name, int hours) {
        ResearchAssociate r=findResearcher(ssNo);
        Project p=findProject(name);
        r.joinProject(p,hours);
    }
    public Lecturer findLecturer(int ssNo) {
        Employee e=employees.get(ssNo);
        if (!(e instanceof Lecturer l)) throw new IllegalArgumentException("Преподаватель не найден");
        return l;
    }
    public Course findCourse(int id) {
        Course c=courses.get(id);
        if (c == null) throw new IllegalArgumentException("Курс не найден");
        return c;
    }
    public void assignCourse(int ssNo, int id) {
        Lecturer l=findLecturer(ssNo);
        Course c=findCourse(id);
        l.teachCourse(c);
    }
    public int getEmployeeCount() {
        return employees.size();
    }
    public Collection<Employee> getEmployees() {
        return List.copyOf(employees.values());
    }
    public List<Faculty> getFaculties() {
        return List.copyOf(faculties);
    }
    public Collection<Course> getCourses() {
        return List.copyOf(courses.values());
    }
    public List<Project> getProjects() {
        return List.copyOf(projects);
    }
}
