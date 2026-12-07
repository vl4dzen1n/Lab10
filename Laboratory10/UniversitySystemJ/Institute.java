import java.util.*;
import java.time.LocalDate;

public class Institute {
    private final String name;
    private final String address;
    public Institute(String name, String address) {
        if (name.isBlank() || address.isBlank()) throw new IllegalArgumentException("Укажите название и адрес");
        this.name=name;
        this.address=address;
    }
    public String getName() {
        return name;
    }
    public String getAddress() {
        return address;
    }
}
