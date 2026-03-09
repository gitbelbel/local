/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.controleurs;

import bel.service.InstanceService;
import bel.serviceImpl.InstanceServiceImpl;
import java.io.IOException;
import java.io.Serializable;
import java.util.List;
import javax.faces.bean.ManagedBean;
import bel.jpa.Instances;
import javax.faces.bean.SessionScoped;

/**
 *
 * @author Administrateur
 */
@ManagedBean
@SessionScoped
public class InstanceControleur extends myControleur implements Serializable{
          private static final long serialVersionUID = 1L;
          private List<Instances> listInstances;
          private InstanceService instanceService;

    public List<Instances> getListInstances() {
        return listInstances;
    }

    public void setListInstances(List<Instances> listInstances) {
        this.listInstances = listInstances;
    }
          
    
    
    public String listInstance()throws IOException {
          
        instanceService = new InstanceServiceImpl();      
        listInstances = instanceService.findAll();
        //FacesContext.getCurrentInstance().getExternalContext().redirect("Instance/instance.xhtml");
        return "/Instance/instance?faces-redirect=true";

    }
}
