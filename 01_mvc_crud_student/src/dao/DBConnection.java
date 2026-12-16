package dao;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

// Small helper class: its only job is to give a database connection.
// Every DAO method calls DBConnection.getConnection() instead of repeating the URL/user/password.
public class DBConnection {

    // Change these 3 values to match your MySQL setup
    private static final String URL = "jdbc:mysql://localhost:3306/college";
    private static final String USER = "root";
    private static final String PASSWORD = "";   // root has no password on this machine (learning setup)

    public static Connection getConnection() throws SQLException {
        return DriverManager.getConnection(URL, USER, PASSWORD);
    }
}
