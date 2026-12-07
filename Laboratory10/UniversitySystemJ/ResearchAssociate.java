import java.util.*;
import java.time.LocalDate;

public class ResearchAssociate extends Employee {
    private final String fieldOfStudy;
    private final Set<Institute> institutes = new LinkedHashSet<>();
    private final List<Participation> participations = new ArrayList<>();
    public ResearchAssociate(int ssNo, String name, String email, String fieldOfStudy, Institute institute) {
        super(ssNo,name,email);
        if (fieldOfStudy.isBlank()) throw new IllegalArgumentException("Укажите область исследований");
        this.fieldOfStudy=fieldOfStudy;
        attachInstitute(institute);
    }
    public void attachInstitute(Institute institute) {
        institutes.add(Objects.requireNonNull(institute));
    }
    public void joinProject(Project project, int hours) {
        if (participations.stream().anyMatch(p -> p.getProject() == project)) throw new IllegalArgumentException("Участие уже зарегистрировано");
        participations.add(new Participation(project,hours));
    }
    public String getFieldOfStudy() {
        return fieldOfStudy;
    }
    public Set<Institute> getInstitutes() {
        return Set.copyOf(institutes);
    }
    public List<Participation> getParticipations() {
        return List.copyOf(participations);
    }
}
