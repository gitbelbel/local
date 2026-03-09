/*
 * To change this template, choose Tools | Templates
 * and open the template in the editor.
 */
package mesClasse;

//import Controleur.Menus;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.LinkedList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.logging.Level;
import java.util.logging.Logger;
import javax.faces.component.UIComponent;
import javax.faces.component.html.HtmlCommandLink;

/**
 *
 * @author BELABBES
 */
public class html {

    // Titre valeur alt
    public static String titre_div(String titre) {
        if ("".equals(titre)) {
            titre = " --- ";
        }
        String ligne = "";
        ligne += "<div class='div_titre' >";
        ligne += titre;
        ligne += "</div>";
        return ligne;
    }

    // LIEN
    public static String link(String titre, String lien) {
        String lien2 = "<a href='";
        lien2 += lien;
        lien2 += "'>";
        lien2 += titre;
        lien2 += "</a>";
        //return "<a href='" + lien + "'>" + titre + "</a>";
        return lien2;
    }

    // Titre fiche_equipement_entete alt
    public static String fiche_equipement_entete(String contexte, int equipement_id) {
        String fiche = "";
        String req_sel = "SELECT\n"
                + "equipements.id,\n"
                + "agences.name AS AGENCE, \n"
                + "articles.`lienphoto` AS lienphoto,\n"
                + "typemats.`name` AS TYPE,\n"
                + "sfamilles.`name` AS SFAMILLE,\n"
                + "articles.`name` AS ARTICLE,\n"
                + "equipements.cab,\n"
                + "equipements.nserie,\n"
                + "equipements.created,\n"
                + "equipements.deleted\n"
                + "FROM equipements INNER JOIN articles ON articles.id = equipements.article_id \n"
                + "INNER JOIN sfamilles ON sfamilles.id = articles.sfamille_id \n"
                + "INNER JOIN typemats ON typemats.id = sfamilles.typemat_id \n"
                + " INNER JOIN agences ON agences.id = equipements.agence_id \n"
                + " WHERE equipements.id = " + equipement_id;
        //ResultSet rs = bel_classe.rs2(req_sel);
        ResultSet rs = new ModelDAO().rs_req(req_sel);
        try {
            if (rs.next()) {
                String lien_photo = contexte + "/resources/img/photo_materiel/" + rs.getString("lienphoto");
                fiche += "<div class='detail' style=' width: 60%; position: relative ; overflow:  auto; height: 300px'>";

                fiche += "<div  style=' top:0px; right:0px;  width: 210px; height:210px; position: absolute '>";
                fiche += "<img src=" + lien_photo + " width='200' height='200' />";
                fiche += "</div>";

                fiche += "<div  style='  width: 60%; top:0px; left:5px; position: absolute '>";
                fiche += "<table>";
                fiche += "<tr><th>ID</th><td>" + rs.getString("ID") + "</td></tr>";
                fiche += "<tr><th>AGENCE</th><td>" + rs.getString("AGENCE") + "</td></tr>";
                fiche += "<tr><th>SFAMILLE</th><td>" + rs.getString("SFAMILLE") + "</td></tr>";
                fiche += "<tr><th>ARTICLE</th><td>" + rs.getString("ARTICLE") + "</td></tr>";
                fiche += "<tr><th>CAB</th><td>" + rs.getString("cab") + "</td></tr>";
                fiche += "<tr><th>N.SERIE</th><td>" + rs.getString("nserie") + "</td></tr>";
                fiche += "</table>";
                fiche += "</div>";
                fiche += "</div>";
            }
            rs.close();
        } catch (SQLException ex) {
            Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return fiche;
    }

    ////////////////////////////////////////////////////////////////////////////
    // Combo_table
    public static String combo_table(String table, String id_select, String where2, String ordre, int init_value) {
        String select = "";
        String where = "";
        String order_by = "";
        //
        if (!"".equals(where2)) {
            where = " WHERE " + where2 + " ";
        }
        //
        if (!"".equals(ordre)) {
            order_by = " ORDER BY " + ordre;
        }
        String req_sel = "SELECT id, name FROM " + table + where + order_by;
        try {
            ResultSet rs = bel.rs(req_sel);
            select += "<select id='" + id_select + "' name='" + id_select + "'>";
            //select = select + "<option value = -1 >Selectioner un élément";
            //select += "</option>";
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
        } catch (SQLException ex) {
            Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return select;
    }

    // Combo_table
    public static String combo_table_init(String table, String id_select, int init_value) {
        String select = "";
        String req_sel = "SELECT id, name FROM " + table;
        /*
         try {
         maConnection conn_db = new maConnection();
         conn_db.execute_req(req_sel);
         ResultSet rs = conn_db.get_rs(req_sel);
         select += "<select id='" + id_select + "' name='" + id_select + "'>";
         //select = select + "<option value = -1 >Selectioner un élément";
         //select += "</option>";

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

         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         */
        return select;
    }

    // Combo_table
    public static String combo_table_init(String table, String id_select, String ordre, int init_value) {
        String select = "";
        String order_by = "";
        if (!"".equals(ordre)) {
            order_by = " ORDER BY " + ordre;
        }
        String req_sel = "SELECT id, name FROM " + table + order_by;
        try {
            ResultSet rs = bel.rs(req_sel);
            select += "<select id='" + id_select + "' name='" + id_select + "'>";
            //select = select + "<option value = -1 >Selectioner un élément";
            //select += "</option>";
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
        } catch (SQLException ex) {
            Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return select;
    }

    // Combo_table
    public static String combo_table_init_sel(String table, String id_select, String ordre, int init_value, String titre_selection) {
        String select = "";
        String order_by = "";
        if (!"".equals(ordre)) {
            order_by = " ORDER BY " + ordre;
        }
        String req_sel = "SELECT id, name FROM " + table + order_by;
        try {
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
        } catch (SQLException ex) {
            Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return select;
    }

    // cb_combo
    public static String cb_combo(String select_id, String where2, String ordre, int init_value) {
        String table = select_id.substring(0, select_id.length() - 3) + "s";
        String select = "";
        String where = "";
        String order_by = "";
        if (!"".equals(ordre)) {
            order_by = " ORDER BY " + ordre;
        }
        //
        if (!"".equals(where2)) {
            where = " WHERE " + where2 + " ";
        }
        //
        String req_sel = "SELECT id, name FROM " + table + where + order_by;
        try {
            ResultSet rs = bel.rs(req_sel);
            select += "<select id='" + select_id + "' name='" + select_id + "'>";
            //select = select + "<option value = -1 >Selectioner un élément";
            //select += "</option>";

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

        } catch (SQLException ex) {
            Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return select;
    }

    // combo_req
    public static String combo_req(String req_sel, String id_select, int init_value) {
        String select = "";
        try {
            ResultSet rs = bel.rs(req_sel);
            select += "<select id='" + id_select + "' name='" + id_select + "'>";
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

        } catch (SQLException ex) {
            Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return select;
    }

    // combo_tableau
    public static String combo_tableau(String[] tableau, String id_select) {
        String select = "";
        select += "<select id='" + id_select + "' name='" + id_select + "'>";
        for (int i = 0; i < tableau.length; i++) {
            String name = tableau[i];
            select += "<option>";
            select += name;
            select += "</option>";
        }
        select += "</select>";
        return select;
    }

    ////////////////////////////////////////////////////////////////////////////
    // MENU HORIZ
    public static String menuDessuTable(String table, String lien) {
        //String menu_dessu = "";
        String menu_dessu = "<div class='div_menu_dessus_crud'>[</div>";
        String req_sel = "SELECT id, name FROM " + table + " ORDER BY ordre";
        ResultSet rs_menu_h = bel.rs(req_sel);
        try {
            rs_menu_h.last();
            //int nb_ligne = rs_menu_h.getRow();
            rs_menu_h.beforeFirst();
            while (rs_menu_h.next()) {
                String item_id = rs_menu_h.getString("id");
                String item = rs_menu_h.getString("name");
                menu_dessu += "<div class='div_menu_dessus_crud'>";
                menu_dessu += "<a href=";
                menu_dessu += lien + "?item_id=" + item_id;
                menu_dessu += ">";
                menu_dessu += item;
                menu_dessu += "</a>";
                menu_dessu += "</div>";
            }
            menu_dessu += "<div class='div_menu_dessus_crud'>]</div>";
        } catch (SQLException ex) {
            //Logger.getLogger(Menus.class.getName()).log(Level.SEVERE, null, ex);
        }
        return menu_dessu;
    }

    // MENU HORIZ AVEC CONDITIONS
    public static String menu_dessu_table(String table, String lien, String where) {
        String menu_dessu = "";
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY ordre";
        System.out.println("req_sel=" + req_sel);
        ResultSet rs_menu_h = bel.rs(req_sel);
        try {
            rs_menu_h.last();
            //int nb_ligne = rs_menu_h.getRow();
            rs_menu_h.beforeFirst();
            while (rs_menu_h.next()) {
                String item_id = rs_menu_h.getString("id");
                String item = rs_menu_h.getString("name");
                menu_dessu += "<div class='div_menu_dessus_crud'>";
                menu_dessu += "<a href=";
                // menu_dessu += lien + "?item_id=" + item_id + "&item=" + item;
                menu_dessu += lien + "?item_id=" + item_id;
                menu_dessu += ">";
                menu_dessu += item;
                menu_dessu += "</a>";
                menu_dessu += "</div>";
            }
        } catch (SQLException ex) {
            //Logger.getLogger(Menus.class.getName()).log(Level.SEVERE, null, ex);
        }
        return menu_dessu;
    }

    // MENU HORIZ
    public static String menuDessuTableParam(String table, String[] lien_pram) {
        String menu_dessu = "";
        String req_sel = "SELECT id, name FROM " + table + " ORDER BY ordre";
        ResultSet rs_menu_h = bel.rs(req_sel);
        try {
            rs_menu_h.last();
            //int nb_ligne = rs_menu_h.getRow();
            rs_menu_h.beforeFirst();
            while (rs_menu_h.next()) {
                String item_id = rs_menu_h.getString("id");
                String item = rs_menu_h.getString("name");
                menu_dessu += "<div class='div_menu_dessus_crud'>";
                menu_dessu += "<a href=";
                //menu_dessu += lien_pram[0] + "?item_id=" + item_id + lien_pram[1];
                menu_dessu += lien_pram[0] + lien_pram[1] + item_id;
                menu_dessu += ">";
                menu_dessu += item;
                menu_dessu += "</a>";
                menu_dessu += "</div>";
            }
        } catch (SQLException ex) {
            //Logger.getLogger(Menus.class.getName()).log(Level.SEVERE, null, ex);
        }
        return menu_dessu;
    }

    public static String menu_dessu_req(String req_sel, String lien) {
        String menu_dessu = "";
        //String req_sel = "SELECT id, name FROM " + table + " ORDER BY ordre";
        ResultSet rs_menu_h = bel.rs(req_sel);
        try {
            rs_menu_h.last();
            //int nb_ligne = rs_menu_h.getRow();
            rs_menu_h.beforeFirst();
            while (rs_menu_h.next()) {
                String item_id = rs_menu_h.getString("id");
                String item = rs_menu_h.getString("name");
                menu_dessu += "<div class='div_menu_dessus_crud'>";
                menu_dessu += "<a href=";
                menu_dessu += lien + "/" + item_id + "/" + item;
                menu_dessu += ">";
                menu_dessu += item;
                menu_dessu += "</a>";
                menu_dessu += "</div>";
            }
        } catch (SQLException ex) {
            //Logger.getLogger(Menus.class.getName()).log(Level.SEVERE, null, ex);
        }
        return menu_dessu;
    }

    //////////////////////////////////////////////////////////////
    /////////////////////////////////////////////////////////////
    // Combo_table MAP COLLECTION
    public static Map combo_table_init_collection(String table, String id_select) {
        Map map = new HashMap();
        String req_sel = "SELECT id, name FROM " + table;
        /*
         try {
         maConnection conn_db = new maConnection();
         conn_db.execute_req(req_sel);
         ResultSet rs = conn_db.get_rs(req_sel);
         while (rs.next()) {
         map.put(rs.getInt("id"), rs.getString("name"));
         }

         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         */
        return map;
    }

    // Combo_table MAP COLLECTION
    public static Map combo_table_init_collection(String table, String id_select, String where, String ordre) {
        Map map = new HashMap();
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        /*
         try {
         maConnection conn_db = new maConnection();
         conn_db.execute_req(req_sel);
         ResultSet rs = conn_db.get_rs(req_sel);
         while (rs.next()) {
         map.put(rs.getInt("id"), rs.getString("name"));
         }

         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         */
        return map;
    }

    // Combo_table MAP COLLECTION
    public static HashMap combo_table_init_collection(String table, String where, String ordre) {
        //HashMap map = new HashMap();
        HashMap map = new HashMap();
        Map<Object, String> mp = new HashMap<Object, String>();
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
        /*
         try {
         maConnection conn_db = new maConnection();
         conn_db.execute_req(req_sel);
         ResultSet rs = conn_db.get_rs(req_sel);
         while (rs.next()) {
         map.put(rs.getInt("id"), rs.getString("name"));
         mp.put(rs.getInt("id"), rs.getString("name"));
         }
         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         */
        return map;
    }
    ////////

    // Combo_table MAP COLLECTION TREE MAP
    public static Map combo_table_init_collection_tm(String table, String where, String ordre) {
        Map<String, String> sortedMap = null;
        TreeMap<String, String> treeMap = null;
        //HashMap map = new HashMap();
        HashMap map = new HashMap();
        Map<Object, String> mp = new HashMap<Object, String>();
        String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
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
         rs.close();
         conn_db.close();
         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         //
         */
        return sortedMap;
    }

    // Combo_table MAP COLLECTION TREE MAP
    public static Map combo_table_init_collection_tm(String req_sel) {
        Map<String, String> sortedMap = null;
        TreeMap<String, String> treeMap = null;
        //HashMap map = new HashMap();
        HashMap map = new HashMap();
        Map<Object, String> mp = new HashMap<Object, String>();
        //String req_sel = "SELECT id, name FROM " + table + " WHERE " + where + " ORDER BY " + ordre;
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
         maConnection conn_db = new maConnection();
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

    // Combo article2
    public static String combo_article2(Long init_value) {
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
         /*
         maConnection conn_db = new maConnection();
         ResultSet rs = conn_db.get_rs(req_sel);
         select += "<select id='article_id'  name='article_id' disabled >";
         select = select + "<option value = -1 >Selectioner une classe";
         select += "</option>";

         while (rs.next()) {
         int article_id = rs.getInt("article_id");
         String couleur_typemat = rs.getString("couleur_typemat");
         String couleur_sfamille = rs.getString("couleur_sfamille");
         String article = rs.getString("article");
         ///
         String sel = "";
         int id = rs.getInt("article_id");
         if (id == init_value) {
         sel = "selected";
         }
         ///
         select += "<option " + sel + " " + " value = " + article_id + "";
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
        try {
            ResultSet rs = bel.rs(req_sel);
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
        return select;
    }

    // Combo article
    public static HtmlCommandLink comboAgenceColor3() {
        UIComponent compo1;
        // Create <h:outputText value="Valor"> for <f:facet name="header"> of 'Valor' column.
        //HtmlOutputText valueHeader = new HtmlOutputText();
        HtmlCommandLink link = null;

        //link.setValue("Bouton");
        link.setId("idLink");
        //
        //valueHeader.setValue("Valor");
        //valueColumn.setHeader(valueHeader);
        //System.out.println("valueHeader=" + valueHeader);
        return link;
    }

    // Combo article
    public static String comboAgenceColor2() {
        String select = "SAAD";
        select += "<UIOutput id='j_idt32' inView='true' rendered='true' transient='false'/>";
        return select;
    }

    // Combo article
    public static String comboAgenceColor(Long region_id) {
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
        try {
            try (ResultSet rs = bel.rs(req_sel)) {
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
            }

        } catch (SQLException ex) {
            Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
        }
        return select;
    }

    //////////////////////////////////////////////////////
    //////////////////////////////////////////////////////
    private static Map sortByComparator(Map unsortMap) {
        List list = new LinkedList(unsortMap.entrySet());

        // sort list based on comparator
        Collections.sort(list, new Comparator() {
            public int compare(Object o1, Object o2) {
                return ((Comparable) ((Map.Entry) (o1)).getValue())
                        .compareTo(((Map.Entry) (o2)).getValue());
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
}
