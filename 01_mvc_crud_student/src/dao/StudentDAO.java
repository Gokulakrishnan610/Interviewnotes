package dao;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;

import model.Student;

// DAO = Data Access Object.
// This is the ONLY class that writes SQL. It talks to the database
// and converts table rows <-> Student objects.
public class StudentDAO {

    // ---------- CREATE ----------
    public boolean addStudent(Student s) {
        String sql = "INSERT INTO students (name, email, age, course) VALUES (?, ?, ?, ?)";
        Connection con = null;
        PreparedStatement ps = null;
        try {
            con = DBConnection.getConnection();
            ps = con.prepareStatement(sql);
            ps.setString(1, s.getName());   // 1st ?  -> name
            ps.setString(2, s.getEmail());  // 2nd ?  -> email
            ps.setInt(3, s.getAge());       // 3rd ?  -> age
            ps.setString(4, s.getCourse()); // 4th ?  -> course

            int rows = ps.executeUpdate();  // returns how many rows were inserted
            return rows > 0;
        } catch (SQLException e) {
            System.out.println("DB error while adding: " + e.getMessage());
            return false;
        } finally {
            close(con, ps, null);
        }
    }

    // ---------- READ (all) ----------
    public List<Student> getAllStudents() {
        List<Student> list = new ArrayList<Student>();
        String sql = "SELECT * FROM students";
        Connection con = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            con = DBConnection.getConnection();
            ps = con.prepareStatement(sql);
            rs = ps.executeQuery();         // SELECT uses executeQuery()

            while (rs.next()) {             // move row by row
                Student s = new Student(
                        rs.getInt("id"),
                        rs.getString("name"),
                        rs.getString("email"),
                        rs.getInt("age"),
                        rs.getString("course"));
                list.add(s);
            }
        } catch (SQLException e) {
            System.out.println("DB error while reading: " + e.getMessage());
        } finally {
            close(con, ps, rs);
        }
        return list;
    }

    // ---------- READ (one by id) ----------
    public Student getStudentById(int id) {
        String sql = "SELECT * FROM students WHERE id = ?";
        Connection con = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            con = DBConnection.getConnection();
            ps = con.prepareStatement(sql);
            ps.setInt(1, id);
            rs = ps.executeQuery();

            if (rs.next()) {
                return new Student(
                        rs.getInt("id"),
                        rs.getString("name"),
                        rs.getString("email"),
                        rs.getInt("age"),
                        rs.getString("course"));
            }
        } catch (SQLException e) {
            System.out.println("DB error while searching: " + e.getMessage());
        } finally {
            close(con, ps, rs);
        }
        return null; // not found
    }

    // ---------- UPDATE ----------
    public boolean updateStudent(Student s) {
        String sql = "UPDATE students SET name = ?, email = ?, age = ?, course = ? WHERE id = ?";
        Connection con = null;
        PreparedStatement ps = null;
        try {
            con = DBConnection.getConnection();
            ps = con.prepareStatement(sql);
            ps.setString(1, s.getName());
            ps.setString(2, s.getEmail());
            ps.setInt(3, s.getAge());
            ps.setString(4, s.getCourse());
            ps.setInt(5, s.getId());

            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            System.out.println("DB error while updating: " + e.getMessage());
            return false;
        } finally {
            close(con, ps, null);
        }
    }

    // ---------- DELETE ----------
    public boolean deleteStudent(int id) {
        String sql = "DELETE FROM students WHERE id = ?";
        Connection con = null;
        PreparedStatement ps = null;
        try {
            con = DBConnection.getConnection();
            ps = con.prepareStatement(sql);
            ps.setInt(1, id);

            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            System.out.println("DB error while deleting: " + e.getMessage());
            return false;
        } finally {
            close(con, ps, null);
        }
    }

    // Always close DB resources, otherwise connections leak.
    private void close(Connection con, PreparedStatement ps, ResultSet rs) {
        try {
            if (rs != null) rs.close();
            if (ps != null) ps.close();
            if (con != null) con.close();
        } catch (SQLException e) {
            System.out.println("Error while closing: " + e.getMessage());
        }
    }
}
