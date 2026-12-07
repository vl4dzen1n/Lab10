import java.time.LocalDate;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        University university = demo();
        Scanner scanner = new Scanner(System.in);
        while (true) {
            System.out.println("\nУниверситетская информационная система");
            System.out.println("1. Структура университета\n2. Сотрудники\n3. Проекты\n4. Курсы\n5. Назначить сотрудника на проект\n6. Назначить курс преподавателю\n7. Добавить учебный курс\n0. Выход");
            System.out.print("Выбор: ");
            if (!scanner.hasNextLine()) return;
            try {
                switch (scanner.nextLine().trim()) {
                    case "1" -> showStructure(university);
                    case "2" -> showEmployees(university);
                    case "3" -> showProjects(university);
                    case "4" -> showCourses(university);
                    case "5" -> assignProject(university, scanner);
                    case "6" -> assignCourse(university, scanner);
                    case "7" -> createCourse(university, scanner);
                    case "0" -> { return; }
                    default -> System.out.println("Неизвестная команда");
                }
            } catch (IllegalArgumentException ex) {
                System.out.println("Ошибка: " + ex.getMessage());
            }
        }
    }

    public static University demo() {
        University u = new University();
        Institute i = new Institute("Программная инженерия", "Университетская пл., 1");
        Institute j = new Institute("Информационные системы", "Университетская пл., 1");
        AdministrativeEmployee dean = new AdministrativeEmployee(101, "Иван Петров", "dean@example.org");
        u.addEmployee(dean);
        Faculty f = new Faculty("Компьютерные науки", dean, i);
        f.addInstitute(j);
        u.addFaculty(f);
        Course c = new Course(1, "UML-моделирование", 4);
        u.addCourse(c);
        u.addCourse(new Course(2, "Базы данных", 3));
        Lecturer l = new Lecturer(102, "Анна Смирнова", "lecturer@example.org", "Разработка ПО", i, c);
        ResearchAssociate r = new ResearchAssociate(103, "Олег Иванов", "research@example.org", "Анализ данных", j);
        r.attachInstitute(i);
        u.addEmployee(l);
        u.addEmployee(r);
        u.addProject(new Project("Цифровой университет", LocalDate.of(2026, 9, 1), LocalDate.of(2027, 6, 30)));
        u.addProject(new Project("Анализ данных", LocalDate.of(2026, 10, 1), LocalDate.of(2027, 5, 31)));
        u.assignProject(102, "Цифровой университет", 40);
        return u;
    }

    public static void showStructure(University u) {
        for (Faculty f : u.getFaculties()) {
            System.out.println(f.getName() + "; декан: " + f.getDean().getName());
            for (Institute i : f.getInstitutes()) System.out.println("  " + i.getName() + " — " + i.getAddress());
        }
    }

    public static void showEmployees(University u) {
        System.out.println("Всего сотрудников: " + u.getEmployeeCount());
        for (Employee e : u.getEmployees()) {
            System.out.println(e.getSsNo() + " | " + e.getName() + " | " + e.getEmail());
            if (e instanceof ResearchAssociate r) {
                System.out.println("  Исследования: " + r.getFieldOfStudy());
                for (Institute i : r.getInstitutes()) System.out.println("  Кафедра: " + i.getName());
                for (Participation p : r.getParticipations()) System.out.println("  Проект: " + p.getProject().getName() + ", " + p.getHours() + " ч.");
            }
            if (e instanceof Lecturer l) for (Course c : l.getCourses()) System.out.println("  Курс: " + c.getName());
        }
    }

    public static void showProjects(University u) {
        for (Project p : u.getProjects()) System.out.println(p.getName() + " | " + p.getStart() + " — " + p.getEnd());
    }

    public static void showCourses(University u) {
        for (Course c : u.getCourses()) System.out.println(c.getId() + " | " + c.getName() + " | " + c.getWeeklyDuration() + " ч/нед.");
    }

    public static void assignProject(University u, Scanner scanner) {
        System.out.print("Социальный код: ");
        int ssNo = Integer.parseInt(scanner.nextLine());
        System.out.print("Название проекта: ");
        String name = scanner.nextLine().trim();
        System.out.print("Количество часов: ");
        int hours = Integer.parseInt(scanner.nextLine());
        u.assignProject(ssNo, name, hours);
        System.out.println("Участие успешно зарегистрировано.");
    }
    public static void assignCourse(University u, Scanner scanner) {
        System.out.print("Социальный код преподавателя: ");
        int ssNo = Integer.parseInt(scanner.nextLine());
        System.out.print("ID курса: ");
        int id = Integer.parseInt(scanner.nextLine());
        u.assignCourse(ssNo, id);
        System.out.println("Курс успешно назначен.");
    }

    public static void createCourse(University u, Scanner scanner) {
        System.out.print("ID курса: ");
        int id = Integer.parseInt(scanner.nextLine());
        System.out.print("Название курса: ");
        String name = scanner.nextLine().trim();
        System.out.print("Часов в неделю: ");
        float hours = Float.parseFloat(scanner.nextLine());
        u.addCourse(new Course(id, name, hours));
        System.out.println("Курс успешно добавлен.");
    }
}
