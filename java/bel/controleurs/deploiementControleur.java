/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.controleurs;

//import javax.inject.Named;

import java.io.Serializable;
import javax.faces.bean.ManagedBean;
import javax.faces.bean.SessionScoped;

//import javax.enterprise.context.Dependent;

/**
 *
 * @author Administrateur
 */
//@Named(value = "deploiementControleur")
//@Dependent
@ManagedBean
@SessionScoped
public class deploiementControleur  extends myControleur implements Serializable {

    /**
     * Creates a new instance of deploiementControleur
     */
    public deploiementControleur() {
    }
    
}
