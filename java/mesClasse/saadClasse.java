/*
 * To change this template, choose Tools | Templates
 * and open the template in the editor.
 */
package mesClasse;

import java.io.File;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.List;

/**
 *
 * @author BELABBES
 */
public class saadClasse {

    // COMBO TABLE
    public static List ListComboTable(String table, String ordre) {
        String select = "";
        String order_by = "";
        if (!"".equals(ordre)) {
            order_by = " ORDER BY " + ordre;
        }
        String req_sel = "SELECT id, name FROM " + table + order_by;
        ResultSet rs = bel.rs(req_sel);
        return null;
    }

    // COMBO TABLE
    public static String combo_table(String table, String id_select, String ordre, int init_value, String titre_selection) {
        String select = "";
        String order_by = "";
        if (!"".equals(ordre)) {
            order_by = " ORDER BY " + ordre;
        }
        String req_sel = "SELECT id, name FROM " + table + order_by;
        try {
            //ResultSet rs = bel_classe.rs(req_sel);
            ResultSet rs = bel.rs(req_sel);
            select += "<select id='" + id_select + "' name='" + id_select + "'>";
            if (!titre_selection.equals("")) {
                select = select + "<option value = -1 >";
                select = select + titre_selection;
                select += "</option>";
            }
            while (rs.next()) {
                String sel = "";
                int id = rs.getInt("id");
                if (id == init_value) {
                    sel = "selected";
                }
                String name = rs.getString("name");
                select += "<option " + sel + " " + " value = " + id + ">";
                select += name;
                select += "</option>";
            }
            select += "</select>";
            rs.close();
        } catch (SQLException ex) {
            //Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return select;
    }

// COMBO REQUETTE
    public static String combo_requette(String req_sel, String id_select, int init_value, String titre_selection) {
        String select = "";
        try {
            //ResultSet rs = bel_classe.rs(req_sel);
            ResultSet rs = bel.rs(req_sel);
            select += "<select id='" + id_select + "' name='" + id_select + "'>";

            if (!titre_selection.equals("")) {
                select = select + "<option value = -1 >";
                select = select + titre_selection;
                select += "</option>";
            }
            while (rs.next()) {
                String sel = "";
                int id = rs.getInt("id");
                if (id == init_value) {
                    sel = "selected";
                }
                String name = rs.getString("name");
                select += "<option " + sel + " " + " value = " + id + ">";
                select += name;
                select += "</option>";
            }
            select += "</select>";
            rs.close();
        } catch (SQLException ex) {
            //Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return select;
    }

    // COMBO REQUETTE
    public static String combo_requette_tab(String req_sel, String id_select, int init_value, String titre_selection) {
        String select = "";
        String[][] tab = null;
        tab = bel.tab_requette(req_sel);
        select += "<select id='" + id_select + "' name='" + id_select + "'>";

        if (!titre_selection.equals("")) {
            select = select + "<option value = -1 >";
            select = select + titre_selection;
            select += "</option>";
        }
        for (int i = 0; i < tab.length; i++) {
            String sel = "";
            int id = Integer.parseInt(tab[i][0]);
            String name = tab[i][1];
            if (id == init_value) {
                sel = "selected";
            }
            select += "<option " + sel + " " + " value = " + id + ">";
            select += name;
            select += "</option>";
        }

        select += "</select>";
        return select;
    }

//////////////////////////////
    // Combo article
    public static String combo_article() {
        String select = "";
        // + "concat( sfamilles.`name`, '->', articles.`name`)  AS article,\n"
        String req_sel = "SELECT\n"
                + " articles.`id` as article_id,\n"
                + " articles.`name` as article,\n"
                + " sfamilles.`name` as sfamille,\n"
                + " sfamilles.ordre as ordre_sfamille,\n"
                + " sfamilles.couleur as couleur_sfamille,\n"
                + " typemats.`name` as typemat,\n"
                + " typemats.ordre as ordre_typemat,\n"
                + " typemats.couleur as couleur_typemat\n"
                + " FROM articles\n"
                + " INNER JOIN sfamilles ON articles.sfamille_id = sfamilles.id\n"
                + " INNER JOIN typemats ON sfamilles.typemat_id = typemats.id\n"
                + " ORDER BY typemats.ordre ASC, sfamilles.ordre ASC, articles.`name` ASC";
        /*
         try {
         Connection conn_db = new ModelDAO().getConnection();
         //maConnection conn_db = new maConnection();
         ResultSet rs = conn_db.get_rs(req_sel);
         select += "<select id='article_id'  name='article_id' >";
         select = select + "<option value = -1 >Selectioner un article";
         select += "</option>";

         while (rs.next()) {
         int article_id = rs.getInt("article_id");
         String couleur_typemat = rs.getString("couleur_typemat");
         String couleur_sfamille = rs.getString("couleur_sfamille");
         String article = rs.getString("article");
         select += "<option value = " + article_id;
         select += " style='color:" + couleur_sfamille + "'>";
         select += article;
         select += "</option>";
         }
         select += "</select>";

         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         */
        return select;
    }

    // Combo Agences
    public static String combo_agence(Long region_id) {
        //region_id = 10L;
        String select = "";
        String req_sel2 = "select id as agence_id, name as agence from agences where region_id = " + region_id + " order by name ";
        String req_sel = "SELECT\n"
                + "categs.couleur AS couleur_categ,\n"
                + "agences.id AS agence_id,\n"
                + "agences.`name` AS agence\n"
                + "FROM agences\n"
                + "INNER JOIN categs ON categs.id = agences.categ_id\n"
                + "WHERE agences.region_id = " + region_id
                + " ORDER BY agences.`name` ";
        /*
         try {
         ResultSet rs = bel_classe.rs(req_sel);
         select += "<select id='agence_id'  name='agence_id' >";
         select = select + "<option" + " style='color:#F00' " + " value = -1 >Equipement par agence";
         select += "</option>";

         while (rs.next()) {
         int agence_id = rs.getInt("agence_id");
         String couleur_categ = rs.getString("couleur_categ");
         String agence = rs.getString("agence");
         select += "<option value = '" + agence_id + "'>";
         //select += "' style='color:" + couleur_categ + "'>";
         //select += "<option>";
         select += agence;
         select += "</option>";
         }
         select += "</select>";

         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         */
        return select;
    }

    // Combo article
    public static String combo_agence_color(Long region_id) {
        String select = "";
        String req_sel = "SELECT\n"
                + "etabs.couleur AS couleur_etab,\n"
                + "etabs.id AS etab_id,\n"
                + "etabs.name AS etab,\n"
                + "etabs.name_abr AS name_abr,\n"
                + "agences.id AS agence_id,\n"
                + "agences.`name` AS agence\n"
                + "FROM agences\n"
                + "INNER JOIN etabs ON etabs.id = agences.etab_id\n"
                + "WHERE agences.region_id = " + region_id
                + " ORDER BY etabs.ordre, agences.`name` ";
        /*
         try {
         ResultSet rs = bel_classe.rs(req_sel);
         select += "<select id='agence_id'  name='agence_id' >";
         select = select + "<option" + " style='color:#F00' " + " value = -1 >Equipement par agence";
         select += "</option>";
         //
         rs.next();
         Long etab_id = rs.getLong("etab_id");
         String etab = rs.getString("etab");
         String couleur_etab = rs.getString("couleur_etab");

         rs.beforeFirst();
         select += "<option disabled ";
         select += " style='font-style: oblique; font-size: larger; font-weight: bold;padding: 5px;  margin-top: 5px ;background:#EAEAEA ;color:" + couleur_etab + "'>";
         select += "::::::::::: " + etab + " :::::::::::";
         select += "</option>";
         rs.beforeFirst();
         //
         while (rs.next()) {
         int agence_id = rs.getInt("agence_id");
         String name_abr = rs.getString("name_abr");
         String agence = rs.getString("agence");
         etab = rs.getString("etab");
         couleur_etab = rs.getString("couleur_etab");
         //
         if (etab_id == rs.getLong("etab_id")) {
         select += "<option value = " + agence_id;
         select += " style='color:" + couleur_etab + "'>";
         select += agence;
         select += "</option>";
         } else {
         select += "<option disabled ";
         select += " style='padding: 5px;  margin-top: 5px ; background:#EAEAEA ;color:" + couleur_etab + "'>";
         select += "::::::::::: " + etab + " :::::::::::";
         select += "</option>";
         etab_id = rs.getLong("etab_id");
         //
         select += "<option value = " + agence_id;
         select += " style='color:" + couleur_etab + "'>";
         select += agence;
         select += "</option>";
         }
         }
         select += "</select>";
         rs.close();


         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         */
        return select;
    }

    // TABLEAU PHOTOS
    public static String tab_photo(String realpath, String path_photo) {
        //String path = realpath + path_photo;
        String path = realpath + "resources/img/" + path_photo;
        String tab_photo = "";
        File file = new File(path);
        File[] files = file.listFiles();
        if (files != null) {
            for (int i = 0; i < files.length; i++) {
                String file_name = files[i].getName();
                String src = " src='../resources/img/" + path_photo + "/" + file_name + "'";
                if (files[i].isFile()) {
                    tab_photo += "<div style='float: left; padding: 5px'>";
                    tab_photo += "<div style='float: left'>";
                    tab_photo += "<img width='50' height='50' id='" + file_name + "' class='photo_materiel' " + src;
                    tab_photo += "/>";
                    tab_photo += "</div>";
                    tab_photo += "</div>";
                }
            }
        }
        return tab_photo;
    }

    // TABLEAU PHOTOS
    public static String tab_photo333(String path) {
        String tab_photo = "";
        String dir = path;
        File file = new File(dir);
        File[] files = file.listFiles();
        if (files != null) {
            for (int i = 0; i < files.length; i++) {
                String absolutePath = files[i].getAbsolutePath();
                String file_name = files[i].getName();
                if (files[i].isDirectory() == true) {
                    absolutePath = "DIR->" + absolutePath;
                } else {
                    absolutePath = "FILE->" + absolutePath;
                }
                tab_photo += "<div style='float: left; padding: 5px'>";
                tab_photo += "<div style='float: left'>";
                tab_photo += "<img class='photo_materiel' src='../resources/img/image_app/" + file_name + " id=" + file_name + " width='50' height='50' alt='P2'/>";
                tab_photo += "</div>";
                tab_photo += "</div>";
            }
        }
        return tab_photo;
    }
}
