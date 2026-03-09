/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.serviceImpl;

import bel.dao.InstanceDAO;
import bel.daoImpl.InstanceDAOImpl;
import java.util.ArrayList;
import java.util.List;
import bel.jpa.Instances;
import bel.service.InstanceService;

/**
 *
 * @author Administrateur
 */
public class InstanceServiceImpl implements InstanceService{
 
 private final InstanceDAO instanceDAO = new InstanceDAOImpl();
 
    @Override
    public List<Instances> findAll() {
        
        List<Instances> list =  new ArrayList<>();
        try {
            list = instanceDAO.findAll();
        } 
        catch (Exception e)   { }
        return list;
    }
    
}
