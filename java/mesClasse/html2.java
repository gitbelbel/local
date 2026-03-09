/*
 * To change this template, choose Tools | Templates
 * and open the template in the editor.
 */
package mesClasse;

import java.util.Enumeration;
import java.util.HashMap;
import java.util.Map;
import javax.servlet.http.HttpServletRequest;

/**
 *
 * @author BELABBES
 */
public class html2 {

    // LIEN AVEC IMAGE
    public static String link_image(String contexte, String lien_image, String lien) {
        String lien2 = "<a href='";
        lien2 += lien;
        lien2 += "'>";
        lien2 += "<img src='" + contexte + "/resources/img/image_app/";
        lien2 += lien_image;
        lien2 += "'/>";
        lien2 += "</a>";
        //return "<a href='" + lien + "'>" + titre + "</a>";
        return lien2;
    }

    // IMAGE
    public static String img(String path, int longueur, int largeur, String tip) {
        //String lien2 = lien;
        //String lien3 = "<a href='" + lien + "'>" + titre + "</a>";
        return "aa";
    }

// Titre valeur
    public static String titre_valeur(String titre, String valeur) {
        if ("".equals(valeur)) {
            valeur = " --- ";
        }
        String ligne = "";
        ligne += "<div class='contneur_titre_valeur'>";
        ligne += "<div class='titre'>" + titre + "</div>";
        ligne += "<div class='valeur'>" + valeur + "</div>";
        ligne += "</div>";
        return ligne;
    }

    // Titre valeur alt
    public static String titre_valeur_alt(String titre, String valeur) {
        if (valeur == "") {
            valeur = " --- ";
        }
        String ligne = "";
        ligne += "<div class='contneur_titre_valeur_alt'>";
        ligne += "<div class='titre'>" + titre + "</div>";
        ligne += "<div class='valeur'>" + valeur + "</div>";
        ligne += "</div>";
        return ligne;
    }

    // Récuprer les param de la request dans map
    public static String aff_valeur_hmap_3col(HashMap map) {
        String tab_params = "";

        tab_params += "<h3>Tableau valeurs MAP a 3 colonnes</h3>\n";
        tab_params += "<table border='1' ";
        tab_params += "<tr>";
        tab_params += "<th>N</th><th>TItre</th><th>Valeur1</th> <th>Valeur2</th>";
        tab_params += "</tr>";
        int i = 1;
        for (Object key : map.keySet()) {
            String colonne = (String) key;
            Object valeur = map.get(colonne);
            String[][] tab_valeur = (String[][]) valeur;
            tab_params += "<tr>";
            tab_params += "<td>" + i + "</td> ";
            tab_params += "<td>" + colonne + "</td> ";
            tab_params += "<td>" + tab_valeur[0][0] + "</td> ";
            tab_params += "<td>" + tab_valeur[0][1] + "</td> ";
            tab_params += "</tr>";
            i++;
        }
        tab_params += "</table>";
        return tab_params;
    }
    ///////////////////////
    // Combo classe

    public static String combo_alphabet() {
        String req_sel = "SELECT name FROM alphabets ORDER BY ordre";
        String select = "";
        /*
         ResultSet rs = bel_classe.rs(req_sel);
         //

         select += "<select id='classe_id' class='ch' dat='A...' >";
         select = select + "<option value = -1 >A..";
         select += "</option>";
         try {
         while (rs.next()) {
         String name = rs.getString("name");
         select += "<option>" + name + "</option>";
         }
         } catch (SQLException ex) {
         Logger.getLogger(html.class.getName()).log(Level.SEVERE, null, ex);
         }
         select += "</select>"
         */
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
        /*
         try {
         ResultSet rs = bel_classe.rs(req_sel);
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
         */
        return select;
    }

    // INCLURE UNE PAGE DANS UNE AUTRE
    public static String inclure_page(String page, String id, String classe) {
        String inclusion = "";
        //inclusion += "<div id='" + id + " class='" + classe + "'>";
        inclusion += "<jsp:include page='" + page + "' ></jsp:include>";
        //inclusion += " </div>";
        return inclusion;
    }

    // Récuprer les param de la request dans enum
    public static String tab_param_request_enum(HttpServletRequest request) {
        String tab_params = "";

        tab_params += "<h1>Tableau des paramètres</h1>\n";
        tab_params += "<table border='1' ";
        tab_params += "<tr>";
        tab_params += "<th>Nom</th> <th>Valeur(s)</th>";
        HashMap map = new HashMap();
        Enumeration NomsParam = request.getParameterNames();
        while (NomsParam.hasMoreElements()) {
            String NomParam = (String) NomsParam.nextElement();
            String[] ValeursParam = request.getParameterValues(NomParam);
            String ValeurParam = ValeursParam[0];
            //Map
            map.put(NomParam, ValeurParam);

            //tab_params += ValeurParam;
            tab_params += "<tr>";
            tab_params += "<td>" + NomParam + "</td> ";
            tab_params += "<td>" + ValeurParam + "</td>";
            tab_params += "</tr>";
        }
        tab_params += "</table>";
        return tab_params;
    }

    // Récuprer les param de la request dans map
    public static String tab_param_request_map(HttpServletRequest request) {
        String tab_params = "";

        tab_params += "<h13>Tableau des paramètres</h3>\n";
        tab_params += "<table border='1' ";
        tab_params += "<tr>";
        tab_params += "<th>Nom</th> <th>Valeur(s)</th>";
        //Map parameterMap = request.getParameterMap();

        Map map = request.getParameterMap();
        for (Object key : map.keySet()) {
            String keyStr = (String) key;
            Object value = map.get(keyStr);
            //System.out.println("Key " + (String) key + "     :    " + value);
            tab_params += "<td>" + keyStr + "</td> ";
            tab_params += "<td>" + value + "</td> ";
            tab_params += "</tr>";
        }
        tab_params += "</table>";

        return tab_params;
    }

    // Récuprer les param de la request dans enum
    public static Map tab_map_param(HttpServletRequest request) {
        HashMap map = new HashMap();
        Enumeration NomsParam = request.getParameterNames();
        while (NomsParam.hasMoreElements()) {
            String NomParam = (String) NomsParam.nextElement();
            String[] ValeursParam = request.getParameterValues(NomParam);
            String ValeurParam = ValeursParam[0];
            //Map
            map.put(NomParam, ValeurParam);
        }
        return map;
    }

    // Récuprer les param de la request dans map
    public static String affiche_map(Map map) {
        String affiche_map = "";
        affiche_map += "<h3>Tableau des paramètres</h3>";
        affiche_map += "<table border='1' >";
        affiche_map += "<tr>";
        affiche_map += "<th>Nom</th> <th>Valeur(s)</th>";
        int i = 1;
        for (Object key : map.keySet()) {
            String keyStr = (String) key;
            Object value = map.get(keyStr);
            affiche_map += "<tr>";
            affiche_map += "<td>" + i + "</td> ";
            affiche_map += "<td>" + keyStr + "</td> ";
            affiche_map += "<td>" + value + "</td> ";
            affiche_map += "</tr>";
            i++;
        }
        affiche_map += "</table>";
        return affiche_map;
    }

    // Récuprer les param de la request dans enum
    public static String aff_valeur_tab(String[] tab) {
        String chain_tab = "";
        chain_tab += "<table boder='1'>";
        chain_tab += "<tr><th>N</th><th>TITRE1</th><th>TITRE2</th></tr>";
        for (int i = 0; i < tab.length; i++) {
            chain_tab += "<tr>";
            chain_tab += "<td>";
            chain_tab += (i + 1);
            chain_tab += "</td>";

            chain_tab += "<td>";
            chain_tab += tab[i];
            chain_tab += "</td>";
            chain_tab += "</tr>";
        }
        chain_tab += "</table>";
        return chain_tab;
    }

    // Récuprer les param de la request dans enum
    public static String aff_valeur_tab_obj(Object[] tab) {
        String chain_tab = "";
        chain_tab += "<table boder='1'>";
        chain_tab += "<tr><th>N</th><th>TITRE1</th><th>TITRE2</th></tr>";
        for (int i = 0; i < tab.length; i++) {
            chain_tab += "<tr>";
            chain_tab += "<td>";
            chain_tab += (i + 1);
            chain_tab += "</td>";

            chain_tab += "<td>";
            chain_tab += tab[i];
            chain_tab += "</td>";
            chain_tab += "</tr>";
        }
        chain_tab += "</table>";
        return chain_tab;
    }

    // Récuprer les param de la request dans enum
    public static String aff_valeur_tab_bidim(String[][] tab) {
        String chain_tab = "";
        chain_tab += "<table boder='1'>";
        chain_tab += "<tr><th>N</th><th>TITRE1</th><th>TITRE2</th></tr>";

        for (int i = 0; i < tab.length; i++) {
            chain_tab += "<tr>";
            chain_tab += "<td>";
            chain_tab += (i + 1);
            chain_tab += "</td>";

            chain_tab += "<td>";
            chain_tab += tab[i][0];
            chain_tab += "</td>";

            chain_tab += "<td>";
            chain_tab += tab[i][1];
            chain_tab += "</td>";

            chain_tab += "</tr>";
        }
        chain_tab += "</table>";
        return chain_tab;
    }

    // Récuprer les param de la request dans map
    public static String aff_valeur_map(Map map) {
        String tab_params = "";

        tab_params += "<h3>Tableau valeurs MAP</h3>\n";
        tab_params += "<table border='1' ";
        tab_params += "<tr>";
        tab_params += "<th>Nom</th> <th>Valeur(s)</th>";
        tab_params += "</tr>";
        //Map parameterMap = request.getParameterMap();
        //Map map = request.getParameterMap();
        for (Object key : map.keySet()) {
            String keyStr = (String) key;
            Object value = map.get(keyStr);
            //System.out.println("Key " + (String) key + "     :    " + value);
            tab_params += "<tr>";
            tab_params += "<td>" + keyStr + "</td> ";
            tab_params += "<td>" + value + "</td> ";
            tab_params += "</tr>";
        }
        tab_params += "</table>";

        return tab_params;
    }
}
