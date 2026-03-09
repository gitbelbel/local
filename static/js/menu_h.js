// JavaScript Document
$(function(){

	jQuery(".div_menu_h").mouseover(function(){
		posleft = jQuery(this).position().left;
		postop = jQuery(this).position().top;
		jQuery(this).next().css('left', posleft) ;
		jQuery(this).next().css('top', postop+18) ;
		
		jQuery(".div_menu_h").removeClass('active_menu_h');
		jQuery(this).addClass('active_menu_h');
		
    	jQuery(".contenu_menu_v").removeClass('active_menu_v');
		jQuery(this).next().addClass('active_menu_v');
	});


	//jQuery(".contenu_menu_v").mouseleave(function(){
		//jQuery(".div_menu_h").removeClass('active_menu_h');
		//jQuery(".contenu_menu2").removeClass('active_menu_v');
	//});	
	

	//jQuery("#conteneur_menu_h").mouseleave(function(){
	//	jQuery(".contenu_menu_v").removeClass('active_menu_v');
	//	jQuery(".div_menu_h").removeClass('active_menu_h');
	//});			

	jQuery("#conteneur_menu_h").mouseleave(function(){
		jQuery(".contenu_menu_v").removeClass('active_menu_v');
		jQuery(".div_menu_h").removeClass('active_menu_h');
	});	
	
	jQuery(".contenu_menu_v").mouseleave(function(){
		jQuery(".contenu_menu_v").removeClass('active_menu_v');
		jQuery(".div_menu_h").removeClass('active_menu_h');
	});		
		
});