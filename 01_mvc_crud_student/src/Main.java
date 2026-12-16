import controller.StudentController;
import dao.StudentDAO;
import view.StudentView;

// Entry point: create the pieces, connect them, start the controller.
public class Main {
    public static void main(String[] args) {
        StudentView view = new StudentView();
        StudentDAO dao = new StudentDAO();
        StudentController controller = new StudentController(view, dao);
        controller.start();
    }
}
