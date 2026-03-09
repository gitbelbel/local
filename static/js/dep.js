// JavaScript Document

jQuery(document).ready(function() {
    //alert("SAAAAAADDDDD");
    //Choix des destinations de déplacements
    jQuery("#agenceDep2").click()(function() {
        alert("saaaaad");
        origine = jQuery("#origine").text();

        agence_sel = jQuery("#agenceDep option:selected").text();
        //destiation = jQuery("#field-destination").val();
        //jQuery("#field-destination").val(destiation + " - " + agence_sel);
        alert(origine);

    });

});
