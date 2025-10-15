import java.util.*;

// Patient class (Data Model)
class Patient {
    String id;
    String name;
    int age;
    String disease;

    // Constructor
    Patient(String id, String name, int age, String disease) {
        this.id = id;
        this.name = name;
        this.age = age;
        this.disease = disease;
    }

    @Override
    public String toString() {
        return String.format("%-5s %-15s %-5d %-15s", id, name, age, disease);
    }
}

public class PatientRecordManagement {

    // Storage
    static ArrayList<Patient> patients = new ArrayList<>();
    static Scanner sc = new Scanner(System.in);

    // Add Patient
    static void addPatient() {
        System.out.print("Enter Patient ID: ");
        String id = sc.next();
        System.out.print("Enter Name: ");
        String name = sc.next();
        System.out.print("Enter Age: ");
        int age = sc.nextInt();
        System.out.print("Enter Disease: ");
        String disease = sc.next();

        patients.add(new Patient(id, name, age, disease));
        System.out.println("Patient added successfully!\n");
    }

    // Display All Patients
    static void displayAll() {
        if (patients.isEmpty()) {
            System.out.println("No patients available!\n");
            return;
        }
        System.out.printf("%-5s %-15s %-5s %-15s\n", "ID", "Name", "Age", "Disease");
        for (Patient p : patients) {
            System.out.println(p);
        }
        System.out.println();
    }

    // Sort by ID
    static void sortByID() {
        Collections.sort(patients, Comparator.comparing(p -> p.id));
        System.out.println("Patients sorted by ID.\n");
    }

    // Sort by Name
    static void sortByName() {
        Collections.sort(patients, Comparator.comparing(p -> p.name.toLowerCase()));
        System.out.println("Patients sorted by Name.\n");
    }

    // Binary Search by ID
    static void searchByID() {
        if (patients.isEmpty()) {
            System.out.println("No records to search.\n");
            return;
        }
        sortByID(); // must be sorted
        System.out.print("Enter Patient ID to search: ");
        String key = sc.next();
        int low = 0, high = patients.size() - 1;
        while (low <= high) {
            int mid = (low + high) / 2;
            int cmp = patients.get(mid).id.compareTo(key);
            if (cmp == 0) {
                System.out.println("Patient Found: " + patients.get(mid) + "\n");
                return;
            } else if (cmp < 0) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        System.out.println("Patient Not Found!\n");
    }

    // Binary Search by Name
    static void searchByName() {
        if (patients.isEmpty()) {
            System.out.println("No records to search.\n");
            return;
        }
        sortByName(); // must be sorted
        System.out.print("Enter Patient Name to search: ");
        sc.nextLine(); // clear buffer
        String key = sc.nextLine().toLowerCase();

        int low = 0, high = patients.size() - 1;
        while (low <= high) {
            int mid = (low + high) / 2;
            int cmp = patients.get(mid).name.toLowerCase().compareTo(key);
            if (cmp == 0) {
                System.out.println("Patient Found: " + patients.get(mid) + "\n");
                return;
            } else if (cmp < 0) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        System.out.println("Patient Not Found!\n");
    }

    // Main Menu
    public static void main(String[] args) {
        while (true) {
            System.out.println("\n--- Patient Record Management ---");
            System.out.println("1. Add Patient");
            System.out.println("2. Display All Patients");
            System.out.println("3. Sort by ID");
            System.out.println("4. Sort by Name");
            System.out.println("5. Search by ID");
            System.out.println("6. Search by Name");
            System.out.println("7. Exit");
            System.out.print("Enter Choice: ");

            int choice = sc.nextInt();
            switch (choice) {
                case 1: addPatient(); break;
                case 2: displayAll(); break;
                case 3: sortByID(); break;
                case 4: sortByName(); break;
                case 5: searchByID(); break;
                case 6: searchByName(); break;
                case 7: System.out.println("Exiting..."); return;
                default: System.out.println("Invalid Choice!\n");
            }
        }
    }
}