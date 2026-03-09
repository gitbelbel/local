$(function() {
    //MENU TR
    jQuery("table tr").mouseover(function() {
        jQuery(this).addClass('hilight');
    });
    jQuery("table tr").mouseleave(function() {
        jQuery(this).removeClass('hilight');
    });

});

function displaying_and_pages222()
{
    if ($('#crud_page').val() === 0)
        $('#crud_page').val('1');

    var crud_page = parseInt($('#crud_page').val());
    var per_page = parseInt($('#per_page').val());
    var total_items = parseInt($('#total_items').html());

    $('#last-page-number').html(Math.ceil(total_items / per_page));

    if (total_items === 0)
        $('#page-starts-from').html('0');
    else
        $('#page-starts-from').html((crud_page - 1) * per_page + 1);

    if (crud_page * per_page > total_items)
        $('#page-ends-to').html(total_items);
    else
        $('#page-ends-to').html(crud_page * per_page);
}