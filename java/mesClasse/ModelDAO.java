//package com.developpez.dao;
package mesClasse;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import javax.naming.Context;
import javax.naming.InitialContext;
import javax.naming.NamingException;
import javax.sql.DataSource;

public class ModelDAO {

    public DataSource dataSource = null;
    public Connection conn = null;
    public Connection connection = null;
    public PreparedStatement prepStat;
    private ResultSet resultSet = null;
    ///
    public String req_sel, req_ajout, req_mod, req_sup, ch_ctrl;

    public Connection getConnection1() {
        try {
            Context initCtx = new InitialContext();
            Context envCtx = (Context) initCtx.lookup("java:comp/env");
            DataSource ds = (DataSource) envCtx.lookup("jdbc/ConnectDB");
            conn = ds.getConnection();
        } catch (NamingException e) {
        } catch (SQLException e) {
        }
        return conn;
    }

    public void setConnection(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    public Connection getConnection() {
        try {
            // Chargement du pilote ok
            Class.forName("com.mysql.jdbc.Driver");

        } catch (Exception ex) {
            System.out.println(" Erreur pilote de " + ex.getMessage());
        }

        try {
            //conn = (Connection) DriverManager.getConnection("jdbc:mysql://localhost/developpez", "developpez.com", "java");
            //conn = (Connection) DriverManager.getConnection("jdbc:mysql://localhost/jdis_str2", "root", "rootbel");
            //conn = (Connection) DriverManager.getConnection("jdbc:mysql://localhost/jdis_str2?useUnicode=yes&characterEncoding=UTF-8", "root", "rootbel");
            ////////conn = (Connection) DriverManager.getConnection("jdbc:mysql://10.5.96.10:3306/jdis_str2?useUnicode=yes&characterEncoding=UTF-8", "root", "rootbel");
            //conn = DriverManager.getConnection("jdbc:mysql://localhost:3306/jdis_str2?useUnicode=yes&characterEncoding=UTF-8", "root", "rootbel");
            //connection = DriverManager.getConnection("jdbc:mysql://localhost:3306/jdis_str2?useUnicode=yes&characterEncoding=UTF-8", "root", "rootbel");
            //conn = DriverManager.getConnection("jdbc:mysql://localhost:3306/jdis_str100?useUnicode=yes&characterEncoding=UTF-8", "root", "rootbel");
            //conn = DriverManager.getConnection("jdbc:mysql://localhost:3306/jsf_hib_spr?useUnicode=yes&characterEncoding=UTF-8", "root", "rootbel");
            conn = DriverManager.getConnection("jdbc:mysql://localhost:3306/sup29?useUnicode=yes&characterEncoding=UTF-8", "root", "");

        } catch (SQLException exc) {
            System.out.println("Erreur de connection " + exc.toString());
        }

        return conn;
    }

    ////////////////////////////////////////////////////////////////////////////////////////
    // SUPPRIMER UNE LIGNE D'UNE TABLE
    public int supLigneTable(String table, Long item_id) {
        prepStat = null;
        String laRequete = null;
        int valErreur = 0;
        try {
            connection = getConnection();
            laRequete = "DELETE FROM  " + table + " WHERE id = ?";
            prepStat = connection.prepareStatement(laRequete);
            prepStat.setLong(1, item_id);
            prepStat.execute();
            //valErreur = prepStat.executeUpdate();
        } catch (Exception ex) {
            valErreur = 0;
            System.out.println("Erreur lors de la sup d'un objet");
        }
        try {
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return valErreur;
    }

    // SUPPRIMER UNE LIGNE D'UNE TABLE
    public void sup_ligne_table(String table, Long item_id) {
        prepStat = null;
        try {
            connection = getConnection();
            prepStat = connection.prepareStatement("DELETE FROM " + table + " WHERE id = ?");
            prepStat.setLong(1, item_id);
            prepStat.execute();
        } catch (Exception ex) {
            System.out.println("Erreur lors de la sup d'un objet");
        }
        try {
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
    }

    // Retourner un string par requette
    public String StringRequette(String req_sel) {
        String string = "0";
        prepStat = null;
        try {
            connection = getConnection();
            prepStat = connection.prepareStatement(req_sel);
            ResultSet resultSet = prepStat.executeQuery();
            if (resultSet.next()) {
                string = resultSet.getString(1);
            }
        } catch (Exception ex) {
            System.out.println("Erreur lors de la sup d'un objet");
        }
        try {
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return string;
    }

    public String getNameById_field(String table, String field, Long id) {
        req_sel = "SELECT " + field + " FROM " + table + " WHERE id = " + id;
        return StringRequette(req_sel);
    }

    // Retourner un RS par requette
    public ResultSet rs_req(String req_sel) {
        prepStat = null;
        resultSet = null;
        try {
            connection = getConnection();
            prepStat = connection.prepareStatement(req_sel);
            resultSet = prepStat.executeQuery();
        } catch (Exception ex) {
            System.out.println("Erreur rs");
        }
        try {
            resultSet.close();
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return resultSet;
    }

    // Retourner un RS par table
    public ResultSet rs_table(String table, String ordre, String where) {
        req_sel = "SELECT * FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        prepStat = null;
        resultSet = null;
        try {
            connection = getConnection();
            prepStat = connection.prepareStatement(req_sel);
            resultSet = prepStat.executeQuery();
        } catch (Exception ex) {
            System.out.println("Erreur RS");
        }
        try {
            resultSet.close();
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return resultSet;
    }

    // Retourner un RS par requette
    public void executer_requette(String req_sel) {
        System.out.println("executer_requette......");
        prepStat = null;
        try {
            System.out.println("try......");
            connection = getConnection();
            prepStat = connection.prepareStatement(req_sel);
            System.out.println("prepStat = " + prepStat);
            prepStat.execute();
            //prepStat.executeQuery();
        } catch (Exception ex) {
            System.out.println("Erreur lors de exécution d'un objet");
        }
        try {
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
    }

    ////////////// DATE INSERSION UPDATE /////////////
    // getLastId
    public String getLastId(String table) {
        req_sel = "SELECT max(Id) as id FROM " + table;
        return StringRequette(req_sel);
    }

    // DATE INSERSION
    public void DateInsert(String table, Long user_id) {
        //Long id = bel_classe.getLastId(table);
        String item_id = StringRequette("SELECT max(Id) as id FROM " + table);
        System.out.println("item_id" + item_id);
        req_mod = "UPDATE " + table + " SET "
                + "created = " + " NOW(),"
                + "modified = " + " NOW(),"
                + "created_by = " + user_id + ","
                + "modified_by = " + user_id
                + " WHERE id = " + item_id;
        System.out.println("req_mod=" + req_mod);
        executer_requette(req_mod);
    }

    // DATE UPDATE
    public void DateUpdate(String table, Long id, Long user_id) {
        req_mod = "UPDATE " + table + " SET "
                + "modified = " + " NOW(),"
                + "modified_by = " + user_id
                + " WHERE id = " + id;
        executer_requette(req_mod);
    }
}
