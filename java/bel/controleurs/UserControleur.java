/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.controleurs;

import java.io.IOException;
import java.io.Serializable;
import javax.faces.bean.SessionScoped;
import javax.faces.context.FacesContext;

/**
 *
 * @author Administrateur
 */

@javax.faces.bean.ManagedBean
//@ManagedBean
@SessionScoped
public class UserControleur  extends myControleur implements Serializable {
    
    
 public String accueil() throws IOException {
        //FacesContext.getCurrentInstance().getExternalContext().redirect("accueil.xhtml");
        return "/accueil?faces-redirect=true";
 }  
 
 
  public String accueil1() throws IOException {
        //FacesContext.getCurrentInstance().getExternalContext().redirect("accueil.xhtml");
        return "/index15?faces-redirect=true";
 }     
}
