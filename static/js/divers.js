// JavaScript Document

//EQUIPEMENTS AGENCE - ALPHABET - ETAB
jQuery(document).ready(function() {
    //alert("salam");
    // jQuery(".exportlinks").hide();
    //
    jQuery("#agenceId").change(function() {
        agence_id = jQuery("#agenceId option:selected").val();
        lien = "../Sfamille/sfamille.xhtml";
        //alert(agence_id);
        window.location = lien;
    });
});

$(function() {
    //EQUIPEMENTS AGENCE
    jQuery("#agence:agenceId").change(function() {
        //agence_id = jQuery("#agence:agenceId option:selected").val();
        //lien = "../Tel/tel?item_id=" + agence_id + "&typemat_id=1";
        //lien = "../Tel/tel.xhtml";
        alert(agence_id);
        //window.location = lien;
        //return true;
    });
    //
    //Recherche agence par alphabet
    jQuery("#alphabet_id").change(function() {
        alphabet = jQuery("#alphabet_id option:selected").text();
        lien = "../Agences/agence_region?alphabet=" + alphabet;
        window.location = lien;
        return true;
    });
    //
    //Recherche agence par etab
    jQuery("#etab_id").change(function() {
        etab_id = jQuery("#etab_id option:selected").val();
        lien = "../Agences/agence_region?etab_id=" + etab_id;
        window.location = lien;
        return true;
    });
});

//MENU TR (ALTERNANCE BACKGRAOUND TR)
$(function() {
    //MENU TR (ALTERNANCE BACKGRAOUND TR)
    jQuery("tbody tr").mouseover(function() {
        jQuery(this).addClass('hilight');
    });

    jQuery("tbody tr").mouseleave(function() {
        jQuery(this).removeClass('hilight');
    });


    jQuery("tbody tr td").mouseover(function() {
        jQuery(this).addClass('hilight2');
    });

    jQuery("tbody tr td").mouseleave(function() {
        jQuery(this).removeClass('hilight2');
    });



    //AGRANDIR PHOTO PAR SURVOL DE LA MINIATURE
    jQuery(".bt_photo").mouseover(function() {
        posleft = jQuery(this).position().left;
        postop = jQuery(this).position().top;
        source = jQuery(this).attr("src");
        jQuery("#photo_article").attr('src', source);
        jQuery(".div_photo_article").css('display', 'block');
        jQuery(".div_photo_article").css('top', postop);
        jQuery(".div_photo_article").css('left', posleft + 25);
    });

    jQuery(".bt_photo").mouseout(function() {
        jQuery(".div_photo_article").css('display', 'none');
    });

});



$(function() {
    //MENU TR (ALTERNANCE BACKGRAOUND TR)
    jQuery("tr").mouseover(function() {
        jQuery(this).addClass('hilight');
    });

    jQuery("tr").mouseleave(function() {
        jQuery(this).removeClass('hilight');
    });


    jQuery("tr td").mouseover(function() {
        jQuery(this).addClass('hilight2');
    });

    jQuery("tr td").mouseleave(function() {
        jQuery(this).removeClass('hilight2');
    });

});



//DEPLACEMENTS
$(function() {

    //lien = $(this).attr('data-url');
    //alert(lien);

    //Choix des destinations de déplacements ___2
    jQuery("#sites").click(function() {
        jQuery("#sites_field_box").toggle('');
    });
    jQuery("#motifs").click(function() {
        jQuery("#motif_sel_field_box").toggle('');
    });
    jQuery("#origines").click(function() {
        jQuery("#liste_origine_field_box").toggle('');
    });



    //DEPLACEMENTS
    //Quand le formulaire ajout dep est chargé
    jQuery("#sites_display_as_box").addClass('div_liste_site_dep');
    jQuery("#motif_sel_display_as_box").addClass('div_liste_site_dep');
    jQuery("#liste_origine_display_as_box").addClass('div_liste_site_dep');

    jQuery("#sites_input_box").addClass('div_liste_site_dep');
    jQuery("#motif_sel_input_box").addClass('div_liste_site_dep');
    jQuery("#liste_origine_input_box").addClass('div_liste_site_dep');

    jQuery("#field-origine").css('color', '#090').css('font-size', '10');
    jQuery("#field-destination").css('color', '#090').css('font-size', '10');
    jQuery("#field-motif").css('color', '#090').css('font-size', '10');

    //jQuery("#field-motif").css('background', '#F00');

    jQuery("#sites_field_box").hide();
    jQuery("#motif_sel_field_box").hide();
    jQuery("#liste_origine_field_box").hide();

    //Choix des origines
    jQuery("#origine_id").change(function() {
        origine_sel = jQuery("#origine_id option:selected").text();
        jQuery("#field-origine").val(origine_sel);
    });
    //Choix des destinations de déplacements
    jQuery("#agence_id").change(function() {
        agence_sel = jQuery("#agence_id option:selected").text();
        destiation = jQuery("#field-destination").val();
        jQuery("#field-destination").val(destiation + " - " + agence_sel);
    });
    //Choix des motifs de déplacements
    jQuery("#motif_id").change(function() {
        motif_sel = jQuery("#motif_id option:selected").text();
        motif = jQuery("#field-motif").val();
        jQuery("#field-motif").val(motif + " - " + motif_sel);
    });

});

// PALETTES COULEURS
$(function() {
    //Liste de choix des couleurs
    jQuery("#field-couleur").focus(function() {
        jQuery("#div_palette_couleur").show();
    });
    jQuery(".div_choix_couleur").click(function() {
        color_choisie = jQuery(this).css('background-color');
        val_color_choisie = jQuery(this).attr('value');
        //alert(val_color_choisie);
        jQuery("#field-couleur").css('background', color_choisie);
        jQuery("#field-couleur").attr('value', val_color_choisie);
    });

    //Liste de choix des photos
    jQuery("#field-lienphoto").focus(function() {
        jQuery("#palette_photo_materiel").show();
    });
    jQuery(".div_photo_pal").click(function() {
        color_choisie = jQuery(this).css('background-color');
        val_id = jQuery(this).attr('id');
        //alert(val_color_choisie);
        jQuery("#field-lienphoto").css('background', color_choisie);
        jQuery("#field-lienphoto").attr('value', val_id);
    });

});

$(function() {
    ///EQUIPEMENTS
    //Ajout article dans add flexgrid ajouter ombre et afficher photo article
    jQuery(".form-display-as-box").addClass('ombre');
    jQuery("#article_id_input_box").addClass('select_list');
    //Ajout class report-success_perso pour personnaliser le message de réussite
    jQuery("#report-success").addClass('report-success_perso');


    //Afficher photo de l'article selectionné
    jQuery("#article_id_input_box").change(function() {
        art_id = jQuery(this).children().val();
        //alert(art_id);
        lien = "http://localhost/ci/index.php/equipements/afficher_photo_art/" + art_id;
        var html1 = jQuery.ajax({url: lien, async: false}).responseText;
        jQuery('#photo_flexgrid_add').show('slow');
        jQuery("#photo_flexgrid_add").empty();
        jQuery("#photo_flexgrid_add").append(html1);
    });
    //

    //Selectionner la sous famille pour mettre a jour la liste des articles
    jQuery("#sfamille_id").change(function() {
        sf_id = jQuery(this).val();
        //alert(sf_id);
        lien = "http://localhost/ci/index.php/articles/liste_article/" + sf_id;
        var html1 = jQuery.ajax({url: lien, async: false}).responseText;
        jQuery("#article_id_input_box").empty();
        jQuery("#article_id_input_box").append(html1);
    });
    //

});

$(function() {
    //Selectionner l'article et afficher sa photo
    jQuery(".photo_materiel").click(function() {
        photo = jQuery(this).attr("id");
        jQuery("#lienphoto").val(photo);
    });
});



$(function() {
    //Selectionner l'article et afficher sa photo
    jQuery("#bt_sup").click(function() {
        confirm("Confirper cette suppression !");
        //photo = jQuery(this).attr("id");
        //jQuery("#lienphoto").val(photo);
    });
});