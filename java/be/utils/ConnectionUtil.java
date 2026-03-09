package be.utils;

/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
/**
 *
 * @author Administrateur
 */
public class ConnectionUtil {
    
    static {
        try {
            Class.forName("com.mysql.jdbc.Driver");
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
    
    public static Connection getNewConnection() throws SQLException{
        return DriverManager.getConnection("jdbc:mysql://localhost/sup2", "root", "");
        
        
    }
}
