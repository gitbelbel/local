/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.controleurs;

import bel.daoImpl.AgencesDAOImpl;
import bel.jpa.Agences;
import bel.service.AgenceService;
import bel.serviceImpl.AgenceServiceImpl;
import java.io.IOException;
import java.io.Serializable;
import java.util.ArrayList;
import java.util.List;
import javax.faces.bean.SessionScoped;

/**
 *
 * @author Administrateur
 */

//@SessionScoped;


@javax.faces.bean.ManagedBean
//@ManagedBean
@SessionScoped
public class AgenceControleur extends myControleur implements Serializable {

      private static final long serialVersionUID = 1L;
      private List<Agences> listAgences;
      private AgenceService agenceService ;
      private List<Agences> listAgencesCombo;
      private ArrayList listAgencesCombo2;

    public ArrayList getListAgencesCombo2() {
        return listAgencesCombo2;
    }

    public void setListAgencesCombo2(ArrayList listAgencesCombo2) {
        this.listAgencesCombo2 = listAgencesCombo2;
    }
      
    public AgenceControleur() {
    }

    public List<Agences> getListAgences() {
        return listAgences;
    }

    public void setListAgences(List<Agences> listAgences) {
        this.listAgences = listAgences;
    }

    public List<Agences> getListAgencesCombo() {
        return listAgencesCombo;
    }

    public void setListAgencesCombo(List<Agences> listAgencesCombo) {
        this.listAgencesCombo = listAgencesCombo;
    }
    
    

      
      
      // /////////////////////////////////////////////////////////////////////////
    public String listAgence2() throws IOException {
        System.out.println("DANS  = = = = listAgence");
        //agenceService = new AgenceServiceImpl();
        //listAgences = agenceService.findAll();
       AgencesDAOImpl agencesDAOImpl = new AgencesDAOImpl();
       listAgences = agencesDAOImpl.fidAll2();
         System.out.println("NB AGENCES = " + listAgences.size());
        //FacesContext.getCurrentInstance().getExternalContext().redirect("../Agence/agence.xhtml");

        return "/Agence/agence?faces-redirect=true";
    }
    
    
       // /////////////////////////////////////////////////////////////////////////
    public String listAgence() throws IOException {
        System.out.println("DANS  = = = = listAgence");
        agenceService = new AgenceServiceImpl();
        listAgences = agenceService.findAll();
       
        System.out.println("NB AGENCES = " + listAgences.size());
         
        //listAgences
        //FacesContext.getCurrentInstance().getExternalContext().redirect("../Agence/agence.xhtml");
        //
        ///EtabDAO etabDAO = new EtabDAO();
        ///listEtabsM = etabDAO.listEtabs();
        //
       //menuDessus = new test().addLink("etabs", "#{agenceControleur.listAgence()}");
        //
        //listAgences = dao.listAgencesEtab(region_id, etab_id);
        return "/Agence/agence?faces-redirect=true";
    }
    
     public String angular1() throws IOException {
        System.out.println("DANS  = = = = angular1");    
         
        //listAgences
        //FacesContext.getCurrentInstance().getExternalContext().redirect("Angular/ang1.jsp");

        //return "/Agence/agence?faces-redirect=true";
        return "/Angular/ang1.jsp";
    }    
     
     public String instance(){
     
         return null;
     }
     public String deploiement() {

        return null;
        }
     
     public ArrayList listAgencesCB() {
        // listAgencesCombo = dao.listAgencesCombo(region_id);
        int region_id = 10;
        //listAgencesCombo = bel.ListTableCombo("agences", " agences.region_id = " + region_id, "agences.name");
        agenceService = new AgenceServiceImpl();
        listAgencesCombo2 = (ArrayList) agenceService.fidAllCombo();
        System.out.println("DANS  = = = = angular1==SSSSSSSSS"+listAgencesCombo2.size());    

        return listAgencesCombo2;
    } 
     
     
     
     
}
