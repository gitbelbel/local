package mesClasse;

public class montantLettre {
	private int mc;
	public String ml = "VIDE";
	private String S = "";
	private final String N_str;
	///
    public montantLettre(int mc) {
		super();
		this.mc = mc;
		 N_str = String.valueOf(mc);
		//
		ml = ml(mc);
	}
////

	public int getMc() {
		return mc;
	}

	public String ml(int N) {
	    //N_str = String.valueOf(N);
	    //.substring(1, 1);
	    //if ($N == intval($N)) {$decimal = "0";} else {$decimal = substr($N_string, -2);}
	    //String un = montant_str.substring(1, 1);
	    //
	    if (N == 0) {
	        S = "";
	        ml = S;
	    }
	    // 10
	    if (N < 10) {
	    	ml = ml_10(N);
	        return ml;
	    }
	    ///////
	    // 20
	    if (N < 20) {
	    	ml = ml_20(N);
	        return ml;
	    }
	    // 100
	    if (N < 100) {
	    	ml = ml_100(N);
	        return ml;
	    }
	    // < 1000
	    if (N < 1000) {
	    	ml = ml_1000(N);
	        return ml;
	    }
	    // <= 9999
	    if (N <= 9999) {
	    	ml = ml_9999(N);
	        return ml;
	    }
	    // <= 99999
	    if (N <= 99999) {
	    	ml = ml_99999(N);
	        return ml;
	    }

	    // <= 999999
	    if (N <= 999999) {
	    	ml = ml_999999(N);
	        return ml;
	    }
	    ////
	    return ml;
	}

	private String ml_10(int N) {
	        ml = "";
	        if (N == 1) {
	            S = "UN";
	            ml = S;
	        }
	        if (N == 2) {
	            S = "DEUX";
	            ml = S;
	        }
	        if (N == 3) {
	            S = "TROIS";
	            ml = S;
	        }
	        if (N == 4) {
	            S = "QUATRE";
	            ml = S;
	        }
	        if (N == 5) {
	            S = "CINQ";
	            ml = S;
	        }
	        if (N == 6) {
	            S = "SIX";
	            ml = S;
	        }
	        if (N == 7) {
	            S = "SEPT";
	            ml = S;
	        }
	        if (N == 8) {
	            S = "HUIT";
	            ml = S;
	        }
	        if (N == 9) {
	            S = "NEUF";
	            ml = S;
	        }
	        return ml;
	    }

	private String ml_100(int N) {
	    if ("1".equals(N_str.substring(1, 1))) {
	        if (N == 21) {
	            S = "VINGT ET UN";
	            ml = S;
	        }
	        //
	        if (N == 31) {
	            S = "TRENTE ET UN ";
	            ml = S;
	        }
	        //
	        if (N == 41) {
	            S = "CINQUANTE ET UN ";
	            ml = S;
	        }
	        //
	        if (N == 51) {
	            S = "CINQUANTE ET UN ";
	            ml = S;
	        }
	        //
	        if (N == 61) {
	            S = "SOIXANTE ET UN ";
	            ml = S;
	        }
	        //
	        if (N == 71) {
	            S = "SOIXANTE ET ONZE ";
	            ml = S;
	        }
	        //
	        if (N == 81) {
	            S = "QUATRE VINGT ET UN ";
	            ml = S;
	        }
	        //
	        if (N == 91) {
	            S = "QUATRE VINGT ET ONZE ";
	            ml = S;
	        }

	    } else {
	        //
	        if (N == 20) {
	            S = "VINGT ";
	            ml = S;
	        }
	        //
	        if (N >= 20 && N <= 29) {
	            S = "VINGT " + ml(N - 20);
	            ml = S;
	        }
	        //
	        if (N == 30) {
	            S = "TRENTE ";
	            ml = S;
	        }
	        //
	        if (N >= 30 && N <= 39) {
	            S = "TRENTE " + ml(N - 30);
	            ml = S;
	        }
	        //
	        if (N == 40) {
	            S = "QUARANTE ";
	            ml = S;
	        }
	        //
	        if (N >= 40 && N <= 49) {
	            S = "QUARANTE " + ml(N - 40);
	            ml = S;
	        }
	        //
	        if (N == 50) {
	            S = "CINQUANTE ";
	            ml = S;
	        }
	        //
	        if (N >= 50 && N <= 59) {
	            S = "CINQUANTE " + ml(N - 50);
	            ml = S;
	        }
	        //
	        if (N == 60) {
	            S = "SOIXANTE ";
	            ml = S;
	        }
	        //
	        if (N >= 60 && N <= 79) {
	            S = "SOIXANTE " + ml(N - 60);
	            ml = S;
	        }
	        //
	        if (N == 80) {
	            S = "QUATRE VINGT ";
	            ml = S;
	        }
	        //
	        if (N >= 80 && N <= 99) {
	            S = "QUATRE VINGT " + ml(N - 80);
	            ml = S;
	        }
	    }
	    ////
	    return ml;
	}




	   private String ml_1000(int N) {
	    int digit = Integer.parseInt(String.valueOf(N).substring(0, 1));
	    if (digit == 1) {
	        S = " CENT " + ml(Integer.parseInt(String.valueOf(N).substring(1, 3)));
	        ml = S;
	    } else {
	        S = ml(Integer.parseInt(String.valueOf(N).substring(0, 1)));
	        S = S + " CENT " + ml(Integer.parseInt(String.valueOf(N).substring(1, 3)));
	        ml = S;
	    }
	    ////
	    return ml;
	}

	    private String ml_20(int N) {
		    ml = "";
		    if (N == 10) {
		        S = "DIX";
		        ml = S;
		    }
		    if (N == 11) {
		        S = "ONZE";
		        ml = S;
		    }
		    if (N == 12) {
		        S = "DOUZE";
		        ml = S;
		    }
		    if (N == 13) {
		        S = "TREIZE";
		        ml = S;
		    }
		    if (N == 14) {
		        S = "QUATORZE";
		        ml = S;
		    }
		    if (N == 15) {
		        S = "QUINZE";
		        ml = S;
		    }
		    if (N == 16) {
		        S = "SEIZE";
		        ml = S;
		    }
		    ////
		    if (N == 17) {
		        S = ml(N - 10);
		        S = "DIX " + S;
		        ml = S;
		    }
		    if (N == 18) {
		        S = ml(N - 10);
		        S = "DIX " + S;
		        ml = S;
		    }
		    if (N == 19) {
		        S = ml(N - 10);
		        S = "DIX " + S;
		        ml = S;
		    }
		    return ml;
		}

	    private String ml_9999(int N) {
	        int digit = Integer.parseInt(String.valueOf(N).substring(0, 1));
	        if (digit == 1) {
	            S = " MILLE " + ml(Integer.parseInt(String.valueOf(N).substring(1, 4)));
	            ml = S;
	        } else {
	            S = ml(Integer.parseInt(String.valueOf(N).substring(0, 1)));
	            S = S + " MILLE " + ml(Integer.parseInt(String.valueOf(N).substring(1, 4)));
	            ml = S;
	        }
	        ////
	        return ml;
	    }

	    private String ml_99999(int N) {
	        int digit = Integer.parseInt(String.valueOf(N).substring(0, 2));
	        S = ml(digit);
	        S = S + " MILLE " + ml(Integer.parseInt(String.valueOf(N).substring(2, 5)));
	        ml = S;
	        return ml;
	    }

	    private String ml_999999(int N) {
	        int digit = Integer.parseInt(String.valueOf(N).substring(0, 3));
	        S = ml(digit);
	        S = S + " MILLE " + ml(Integer.parseInt(String.valueOf(N).substring(3, 6)));
	        ml = S;
	        return ml;
	    }
	    /////////////////

	    public void setMc(int mc) {
			this.mc = mc;
		}


}
