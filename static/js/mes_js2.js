$("#foo").change(function() { 
    $.ajax({
      type: 'GET',
      url: '/test/',
      data: {
          'SomeData': $("#SomeData").val()
      },
      success: function(data) {
          alert("Got response from server ...", data);
      }
    });
});
