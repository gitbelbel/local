/*
 * To change this template, choose Tools | Templates
 * and open the template in the editor.
 */
package mesClasse;

//import static divers.compo.Compo.createMethodExpression;
import java.io.File;
import java.sql.Connection;
import java.sql.Date;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.ResultSetMetaData;
import java.sql.SQLException;
import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.LinkedList;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.TreeMap;
import java.util.logging.Level;
import java.util.logging.Logger;
import javax.faces.component.UIPanel;
import javax.faces.component.UIParameter;
import javax.faces.component.UISelectItems;
import javax.faces.component.html.HtmlSelectOneMenu;
import javax.faces.context.ExternalContext;
import javax.faces.context.FacesContext;
import org.primefaces.component.commandlink.CommandLink;

/**
 *
 * @author BELABBES
 */
public class bel {

    // ACTIVER DESACTIVER CHAMP
    public static void AtiverDesactiver(String table, Long id, Long type) {
        String champ = "date_activation";
        if (type == 0) {
            champ = "date_desactivation";
        }
        try {
            String req_mod = "UPDATE " + table + " SET actif = " + type + ", " + champ + " =  NOW() WHERE id = " + id;
            executer_requette(req_mod);
        } catch (Exception e) {
            //JOptionPane.showMessageDialog(null, action + " impossible !!!");
        }
    }

    // COMBO REQUETTE MAP COLLECTION TREE MAP
    public static Map combo_collection_tm(String req_sel) {
        Map<String, String> sortedMap = null;
        new HashMap();
        new HashMap<Object, String>();
        /*
         try {
         maConnection conn_db = new maConnection();
         conn_db.execute_req(req_sel);
         ResultSet rs = conn_db.get_rs(req_sel);
         while (rs.next()) {
         map.put(rs.getInt("id"), rs.getString("name"));
         mp.put(rs.getInt("id"), rs.getString("name"));
         }
         ////
         treeMap = new TreeMap<String, String>(map);
         sortedMap = sortByComparator(map);
         ////
         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         */
        return sortedMap;
    }

    public static ArrayList comboAgence(int region_id) {
        ArrayList liste = new ArrayList();
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        connection = new ModelDAO().getConnection();
        //String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        String req_sel = "SELECT id, name FROM agences WHERE region_id = " + region_id + " ORDER BY name";
        try {
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            beanTable bt = new beanTable();
            bt.setId(-1);
            bt.setName("Selectionner une agence...");
            liste.add(bt);
            while (rs.next()) {
                int id = rs.getInt("id");
                String name = rs.getString("name");
                bt = new beanTable();
                bt.setId(id);
                bt.setName(name);
                liste.add(bt);
            }
            rs.close();
            prepStat.close();
            connection.close();
        } catch (SQLException ex) {
            Logger.getLogger(bel.class.getName()).log(Level.SEVERE, null, ex);
        }
        return liste;
    }

    // Afficher date au format dd/mm/yyyy
    public static String date_fr(String date) {
        return date.substring(8, 10) + "-" + date.substring(5, 7) + "-" + date.substring(0, 4);
    }

    // DATE INSERSION
    public static void date_insert(String table, Long user_id) {
        String item_id = string_requette("SELECT max(Id) as id FROM " + table);
        String req_mod = "UPDATE " + table + " SET "
                + "created = " + " NOW(),"
                + "modified = " + " NOW(),"
                + "created_by = " + user_id + ","
                + "modified_by = " + user_id
                + " WHERE id = " + item_id;
        executer_requette(req_mod);
    }

    // Afficher date du jour FR
    public static String date_jour_courte_en() {
        String date_jour;
        java.text.SimpleDateFormat formater = new java.text.SimpleDateFormat("yyyy-MM-dd");
        java.util.Date date = new java.util.Date();
        date_jour = formater.format(date);
        return date_jour;
    }

    // Afficher date du jour
    public static String date_jour_courte_fr() {
        String date_jour;
        java.text.SimpleDateFormat formater = new java.text.SimpleDateFormat("dd-MM-yyyy");
        java.util.Date date = new java.util.Date();
        date_jour = formater.format(date);
        return date_jour;
    }

    // Afficher date du jour au format long
    public static String date_jour_longue() {
        String date_jour;
        java.text.SimpleDateFormat formater = new java.text.SimpleDateFormat("dd_MM_yyyy_H_mm");
        java.util.Date date = new java.util.Date();
        date_jour = formater.format(date);
        return date_jour;
    }

    // DATE UPDATE
    public static void date_update(String table, Long id, Long user_id) {
        String req_mod = "UPDATE " + table + " SET "
                + "modified = " + " NOW(),"
                + "modified_by = " + user_id
                + " WHERE id = " + id;
        executer_requette(req_mod);
    }

    // EXECUTER UNE REQUETTE
    public static void executer_requette(String req_sel) {
        Connection connection = null;
        PreparedStatement prepStat = null;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            prepStat.execute();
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

    public static String getPath() {
        ExternalContext tmpEC;
        tmpEC = FacesContext.getCurrentInstance().getExternalContext();
        String realPath = tmpEC.getRealPath("/");
        return realPath;
    }

    // récupérer les noms des colonnes d'un ResultSet sous forme de tableau de String :
    public static String[] getTabColonneRs(ResultSet rs) throws SQLException {
        ResultSetMetaData rs_metadata = rs.getMetaData();
        String[] tab_colonne = new String[rs_metadata.getColumnCount()];
        for (int i = 0; i < tab_colonne.length; i++) {
            String nomColonne = rs_metadata.getColumnName(i + 1);
            tab_colonne[i] = nomColonne;
        }
        return tab_colonne;
    }

    // Récupérer les noms des colonnes d'un table sous forme de tableau de String :
    public static String[] getTabColonneTable(String table) {
        String[] tab_colonne = null;
        ResultSet rs = bel.rs(table);
        ResultSetMetaData rs_metadata;
        try {
            rs_metadata = rs.getMetaData();
            tab_colonne = new String[rs_metadata.getColumnCount()];
            for (int i = 0; i < tab_colonne.length; i++) {
                String nomColonne = rs_metadata.getColumnName(i + 1);
                tab_colonne[i] = nomColonne;
            }
        } catch (SQLException ex) {
            Logger.getLogger(bel.class.getName()).log(Level.SEVERE, null, ex);
        }
        return tab_colonne;
    }

    // LISTE FILE
    public static String[] liste_file(String directoryPath) {
        String[] tab_file = null;
        File directory = new File(directoryPath);
        if (!directory.exists()) {
            //System.out.println("Le fichier/répertoire '" + directoryPath + "' n'existe pas");
        } else if (!directory.isDirectory()) {
            //System.out.println("Le chemin '" + directoryPath + "' correspond à un fichier et non à un répertoire");
        } else {
            File[] subfiles = directory.listFiles();
            tab_file = new String[subfiles.length];
            for (int i = 0; i < subfiles.length; i++) {
                tab_file[i] = subfiles[i].getName();
            }
        }
        return tab_file;
    }

   

    public static List<beanTable> ListBeanTable(String table, String where, String ordre) {
        List<beanTable> ltb = new ArrayList();
        //
        //ArrayList liste = new ArrayList();
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        connection = new ModelDAO().getConnection();
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        try {
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            while (rs.next()) {
                int id = rs.getInt("id");
                String name = rs.getString("name");
                beanTable bt = new beanTable();
                bt.setId(id);
                bt.setName(name);
                //liste.add(bt);
                ltb.add(bt);
            }
            rs.close();
            prepStat.close();
            connection.close();
        } catch (SQLException ex) {
            Logger.getLogger(bel.class.getName()).log(Level.SEVERE, null, ex);
        }
        return ltb;
    }

    public static ArrayList ListTableCombo(String table, String where, String ordre) {
        ArrayList liste = new ArrayList();
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        connection = new ModelDAO().getConnection();
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        try {
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            while (rs.next()) {
                int id = rs.getInt("id");
                String name = rs.getString("name");
                beanTable bt = new beanTable();
                bt.setId(id);
                bt.setName(name);
                liste.add(bt);
            }
            rs.close();
            prepStat.close();
            connection.close();
        } catch (SQLException ex) {
            Logger.getLogger(bel.class.getName()).log(Level.SEVERE, null, ex);
        }
        return liste;
    }

    public static ArrayList ListSelectivePlace(int place_id, String where, String ordre) {
        ArrayList liste = new ArrayList();
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        connection = new ModelDAO().getConnection();
        //String req_sel = "SELECT id, name FROM places WHERE " + where + " ORDER BY " + ordre;
        String req_sel = "SELECT id, name FROM places WHERE " + where + " and id <> " + place_id + " ORDER BY " + ordre;
        try {
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            while (rs.next()) {
                int id = rs.getInt("id");
                String name = rs.getString("name");
                beanTable bt = new beanTable();
                bt.setId(id);
                bt.setName(name);
                liste.add(bt);
            }
            rs.close();
            prepStat.close();
            connection.close();
        } catch (SQLException ex) {
            Logger.getLogger(bel.class.getName()).log(Level.SEVERE, null, ex);
        }
        return liste;
    }

    // COMBO TABLE MAP COLLECTION TREE MAP
    public static Map ListTableCombo2(String table, String where, String ordre) {
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        //
        Map<String, String> sortedMap = null;
        HashMap map = new HashMap();
        Map<Object, String> mp = new HashMap<>();
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            while (rs.next()) {
                map.put(rs.getString("name"), rs.getInt("id"));
                mp.put(rs.getInt("id"), rs.getString("name"));
            }
            new TreeMap<>(map);
            sortedMap = sortByComparator(map);
            ////
            rs.close();
            prepStat.close();
            connection.close();
        } catch (SQLException ex) {
            // Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return sortedMap;
    }

    // COMBO TABLE MAP COLLECTION TREE MAP
    public static List<Object> ListTableCombo3(String table, String where, String ordre) {
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        //
        List<Object> list = null;
        //
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            while (rs.next()) {
                list.add(rs.getInt("id"), rs.getString("name"));
            }
            ////
            rs.close();
            prepStat.close();
            connection.close();
        } catch (SQLException ex) {
            // Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return list;
    }

    // COMBO TABLE MAP COLLECTION TREE MAP
    public static Map ListTableCombo4(String table, String where, String ordre) {
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        //
        Map<String, String> sortedMap = null;
        HashMap map = new HashMap();
        Map<Object, String> mp = new HashMap<>();
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            while (rs.next()) {
                map.put(rs.getInt("id"), rs.getString("name"));
                mp.put(rs.getInt("id"), rs.getString("name"));
            }
            new TreeMap<>(map);
            sortedMap = sortByComparator(map);
            ////
            rs.close();
            prepStat.close();
            connection.close();
        } catch (SQLException ex) {
            // Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return sortedMap;
    }

    public static ArrayList ListTableComboAction() {
        ArrayList liste = new ArrayList();
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        connection = new ModelDAO().getConnection();
        String req_sel = "SELECT actions.id as id, "
                + " CONCAT(controleurs.`name`, ' - ', actions.`name`, ' ==> ', actions.`titre`) as name  " + "  FROM actions "
                + "  INNER JOIN controleurs ON actions.controleur_id = controleurs.id "
                + " where  actions.id>214 "
                + "  ORDER BY controleurs.`name` ASC, actions.`name` ASC";
        try {
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            while (rs.next()) {
                int id = rs.getInt("id");
                String name = rs.getString("name");
                beanTable bt = new beanTable();
                bt.setId(id);
                bt.setName(name);
                liste.add(bt);
            }
            rs.close();
            prepStat.close();
            connection.close();
        } catch (SQLException ex) {
            Logger.getLogger(bel.class.getName()).log(Level.SEVERE, null, ex);
        }
        return liste;
    }

    // TAB D'UNE REQUETTE
    public static Map map_requette(String req_sel) {
        Map map = new HashMap();
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            while (rs.next()) {
                String id = rs.getString("id");
                String name = rs.getString("name");
                map.put(id, name);
                //System.out.println(id + "--> " + name);
            }
        } catch (Exception e) {
        }
        try {
            rs.close();
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return map;
    }

    public static String mois(int intMois) {
        String mois = "Janvier";
        if (intMois == 1) {
            mois = "Janvier";
        }
        if (intMois == 2) {
            mois = "Fevrier";
        }
        if (intMois == 3) {
            mois = "Mars";
        }
        if (intMois == 4) {
            mois = "Avril";
        }
        if (intMois == 5) {
            mois = "Mai";
        }
        if (intMois == 6) {
            mois = "Juin";
        }
        if (intMois == 7) {
            mois = "Juillet";
        }
        if (intMois == 8) {
            mois = "Aout";
        }
        if (intMois == 9) {
            mois = "Septembre";
        }
        if (intMois == 10) {
            mois = "Octobre";
        }
        if (intMois == 11) {
            mois = "Novembre";
        }
        if (intMois == 12) {
            mois = "Decembre";
        }
        return mois;
    }

    ////////////// DATE INSERSION UPDATE /////////////
    // RETOURNER NAME PAR ID
    public static String name_by_id_field(String table, String field, Long id) {
        String req_sel = "SELECT " + field + " FROM " + table + " WHERE id = " + id;
        return string_requette(req_sel);
    }

    ///////////////////////////////////////////////////////////////////////////////////////
///////////////////////////// METADATA ////////////////////////////////////////////////
    // NB LIGNE PAR RS
    public static int nb_ligne_rs(ResultSet rs) {
        int nb_ligne = 0;
        if (rs != null) {
            try {
                if (rs.next()) {
                    rs.last();
                    nb_ligne = rs.getRow();
                    rs.beforeFirst();
                }
            } catch (SQLException ex) {
                Logger.getLogger(bel.class.getName()).log(Level.SEVERE, null, ex);
            }
        }
        return nb_ligne;
    }

    /////////////////////////////////////////////////////////////////
    // RETOURNER UN RS PAR TABLE
    public static ResultSet rs(String req_sel) {
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
        } catch (Exception e) {
        }
        try {
            //rs.close();
            //prepStat.close();
            //connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return rs;
    }

    // RETOURNER UN RS PAR REQUETTE
    public static ResultSet rs(String table, String ordre, String where) {
        String req_sel = "SELECT * FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
        } catch (Exception e) {
        }
        try {
            //rs.close();
            //prepStat.close();
            //connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return rs;
    }

    // DSIMPLE DATE
    public static String simple_date(Date d) {
        SimpleDateFormat dateStandard = new SimpleDateFormat("yyyy/MM/dd");
        return dateStandard.format(d);
    }

    // DATE STANDARD 2
    public static String simple_date2(Date d) {
        String txtDate = new SimpleDateFormat("yyyy/MM/dd", Locale.FRANCE).format(new java.util.Date());
        return txtDate;
    }

// TRIER UN MAP
    private static Map sortByComparator(Map unsortMap) {
        List list = new LinkedList(unsortMap.entrySet());

        // sort list based on comparator
        Collections.sort(list, new Comparator() {
            @Override
            public int compare(Object o1, Object o2) {
                return ((Comparable) ((Map.Entry) o1).getValue())
                        .compareTo(((Map.Entry) o2).getValue());
            }
        });

        // put sorted list into map again
        //LinkedHashMap make sure order in which keys were inserted
        Map sortedMap = new LinkedHashMap();
        for (Iterator it = list.iterator(); it.hasNext();) {
            Map.Entry entry = (Map.Entry) it.next();
            sortedMap.put(entry.getKey(), entry.getValue());
        }
        return sortedMap;
    }

    // RETOURNER STRING PAR REQUETTE
    public static String string_requette(String req_sel) {
        String string = "0";
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet resultSet = null;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            resultSet = prepStat.executeQuery();
            if (resultSet.next()) {
                string = resultSet.getString(1);
            }
        } catch (Exception ex) {
            System.out.println("Erreur : " + ex);
        }
        try {
            resultSet.close();
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return string;
    }

    // DSIMPLE DATE
    public static java.util.Date string_to_date(String string_date) {
        java.util.Date parseDate = null;
        SimpleDateFormat dateStandard = new SimpleDateFormat("yyyy/MM/dd");
        try {
            //parse_date = (Date) dateStandard.parse(string_date);
            parseDate = dateStandard.parse(string_date);
        } catch (ParseException ex) {
            Logger.getLogger(bel.class.getName()).log(Level.SEVERE, null, ex);
        }
        return parseDate;
    }

    // SUPPRIMER UNE LIGNE D'UNE TABLE
    public static void sup_ligne_table(String table, Long item_id) {
        Connection connection = null;
        PreparedStatement prepStat = null;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement("DELETE FROM " + table + " WHERE id = ?");
            prepStat.setLong(1, item_id);
            prepStat.execute();
        } catch (Exception ex) {
            System.out.println("Erreur : " + ex);
        }
        try {
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
    }
    //////////////////////////////////////////////////////////////////////

    // TAB D'UNE REQUETTE
    public static String[][] tab_requette(String req_sel) {
        String[][] tab = null;
        //
        Connection connection = null;
        PreparedStatement prepStat = null;
        ResultSet rs = null;
        try {
            connection = new ModelDAO().getConnection();
            prepStat = connection.prepareStatement(req_sel);
            rs = prepStat.executeQuery();
            rs.last();
            int long_tab = rs.getRow();
            rs.beforeFirst();
            //
            tab = new String[long_tab][2];
            ///
            int i = -1;
            while (rs.next()) {
                i++;
                String id = rs.getString("id");
                String name = rs.getString("name");
                tab[i][0] = id;
                tab[i][1] = name;
            }
        } catch (Exception e) {
        }
        try {
            rs.close();
            prepStat.close();
            connection.close();
        } catch (Exception ex) {
            System.out.println("Impossible de fermer un objet");
        }
        return tab;
    }

    // CHERCHER SI UNE VALEUR EXISTE DANS UN TABLEAU
    public static boolean valeur_dans_tab(String tab[], String valeur) {
        boolean existe = false;
        for (int i = 0; i < tab.length; i++) {
            if (valeur.equals(tab[i])) {
                existe = true;
                i = 99999;
            }
        }
        return existe;
    }

    ////////////// DATE INSERSION UPDATE /////////////
    // LAST ID
    public String last_id(String table) {
        String req_sel = "SELECT max(Id) as id FROM " + table;
        return string_requette(req_sel);
    }

 

    //// MENU DESSUS
    public static UIPanel comboAgenceAccueil() {
        System.out.println("UIPanel  =");
        //List<beanTable> ListBeanTable = bel.ListBeanTable(table, " 1=1 ", table + ".ordre");
        //
        UIPanel panel = new UIPanel();
        HtmlSelectOneMenu hsom = new HtmlSelectOneMenu();
        UISelectItems selectItem = new UISelectItems();
        //
        hsom.setId("agenceId2");
        selectItem.setValue("val1");
        hsom.getChildren().add(selectItem);
        //
        //UIParameter param;
        panel.getChildren().add(hsom);

        return panel;
    }

    ///BETWEEN DATES
    public static boolean between(java.util.Date date, java.util.Date dateStart, java.util.Date dateEnd) {
        if (date != null && dateStart != null && dateEnd != null) {
            if (date.after(dateStart) && date.before(dateEnd)) {
                return true;
            }
        }
        return true;
    }
}
