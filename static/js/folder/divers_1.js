// JavaScript Document
$(function() {

    //MENU TR
    jQuery("table tr").mouseover(function() {
        jQuery(this).addClass('hilight');
    });
    jQuery("table tr").mouseleave(function() {
        jQuery(this).removeClass('hilight');
    });


    //lien = $(this).attr('data-url');
    //alert(lien);

    //Affichage photo par survol de lap hoto miniature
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



    ///EQUIPEMENTS
    //Ajout article dans add flexgrid ajouter ombre et afficher photo article
    jQuery(".form-display-as-box").addClass('ombre');
    jQuery("#article_id_input_box").addClass('select_list');
    //Ajout class report-success_perso pour personnaliser le message de réussite
    jQuery("#report-success").addClass('report-success_perso');


    //Afficher photo de l'article selectionné
    jQuery("#field-article_id").change(function() {
        art_id = jQuery(this).val();
        //alert(art_id);
        //lien = "http://localhost/ci/index.php/equipements/afficher_photo_art/" + art_id;
        //var html1 = jQuery.ajax({ url: lien, async: false }).responseText;
        //jQuery('#photo_flexgrid_add').show('slow');
        ////jQuery("#photo_flexgrid_add").empty();
        //jQuery("#photo_flexgrid_add").append(html1);
    });
    //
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



    //Recherche agence par alphabet
    jQuery("#classe_id3333").change(function() {
        //alpha = jQuery("#critere_rech_alphabet option:selected").text();
        classe_id = jQuery("#classe_id option:selected").val();
        lien = "http://localhost:8080/nibrass/Eleves/eleve_classe/" + classe_id;
        window.location = lien;
        return true;
    });


    //Recherche agence par alphabet
    jQuery("#critere_rech_alphabet").change(function() {
        //alpha = jQuery("#critere_rech_alphabet option:selected").text();
        agence_id = jQuery("#critere_rech_alphabet option:selected").val();
        lien = "http://localhost/ci/index.php/agences/agence/" + agence_id + "/0";
        window.location = lien;
        return true;
    });



});


$(function() {
    //MENU TR
    jQuery("table tr").mouseover(function() {
        jQuery(this).addClass('hilight');
    });
    jQuery("table tr").mouseleave(function() {
        jQuery(this).removeClass('hilight');
    });

});




$('.delete-row_bel').live('click', function() {
    //alert('Salam');
    var delete_url = $(this).attr('href');

    //if( confirm( message_alert_delete ) )
    if (confirm('Sur de supprimer cet axe ? ' + delete_url))
    {
        $.ajax({
            url: delete_url,
            dataType: 'json',
            success: function(data)
            {
                if (data.success)
                {
                    $('#ajax_refresh_and_loading').trigger('click');
                    $('#report-success').html(data.success_message).slideUp('fast').slideDown('slow');
                    $('#report-error').html('').slideUp('fast');
                }
                else
                {
                    $('#report-error').html(data.error_message).slideUp('fast').slideDown('slow');
                    $('#report-success').html('').slideUp('fast');

                }
            }
        });
    }

    return false;
});


//Spanne des liens thèmes
$('.span_theme').live('click', function() {
    var lien = $(this).attr('href');
    //alert(lien);

    $.ajax({
        url: lien,
        dataType: 'json',
        success: function(data)
        {
            if (data.success)
            {
                $('#ajax_refresh_and_loading').trigger('click');
                $('#report-success').html(data.success_message).slideUp('fast').slideDown('slow');
                $('#report-error').html('').slideUp('fast');
            }
            else
            {
                $('#report-error').html(data.error_message).slideUp('fast').slideDown('slow');
                $('#report-success').html('').slideUp('fast');

            }
        }
    });

});
