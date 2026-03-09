
//EQUIPEMENTS AGENCE - ALPHABET - ETAB
jQuery(document).ready(function() {
    alert("salam");
    // jQuery(".exportlinks").hide();
    //
    jQuery("#agenceId").change(function() {
        agence_id = jQuery("#agenceId option:selected").val();
        lien = "../Sfamille/sfamille.xhtml";
        //alert(agence_id);
        window.location = lien;
    });
});

 



function change_select_article111() {
	//alert('retrieveGuests');
    //var url = '/ajaxLienphoto';
    articleId = $("#articleId option:selected").val();
    url = 'photoarticle/345';
    url2 = '{% url "photoarticle" %}'
    alert(url);
    alert(url2);
    article = $("#articleId option:selected").text();
    //$("#article").text(article);
    document.getElementById("#article").text
    //$("#div-photo-article").load(url)
    document.getElementById("#div-photo-article").load("<p1>LOAD IN DIV</p1>" );
   
}

function changement() {

    alert("Salam")
    // $("#changer").on("change",function(){
    //     alert("Salam")
    //     $("#content").load("photoarticle/345");
    // });
}

function change_select_article444() {
	//alert('retrieveGuests');
    //var url = '/ajaxLienphoto';
    articleId = $("#articleId option:selected").val();
    //alert(articleId );
    //url = 'photoarticle/' + articleId;
    url = 'photoarticle/345';
    url2: '{% url "photoarticle" %}'
    alert(url);
    article = $("#articleId option:selected").text();
    $("#article").text(article);
    //$("#article").text("testing");
	//alert(article);
    //if ($('#searchSurname').val() != '') {
    //    url = url + '/' + $('#searchSurname').val();
    //}
    $("#div-photo-article").load(url)
}



$("#articleId").change_select_article3(function() { 
    alert("SALAAAAM");
    $.ajax({
      type: 'POST',
      url: '/photoarticle/345',
      data: {
          'some_data_from_page': $("#some_data_from_page").val()
      },
      success: function(data) {
          alert("Got response from server ...", data);
      }
    });
});

