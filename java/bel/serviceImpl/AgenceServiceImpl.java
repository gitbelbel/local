/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.serviceImpl;

import bel.dao.AgenceDAO;
import bel.daoImpl.AgencesDAOImpl;
import bel.jpa.Agences;
import bel.service.AgenceService;
import java.util.ArrayList;
import java.util.List;

/**
 *
 * @author Administrateur
 */
public class AgenceServiceImpl implements AgenceService {
         private static final long serialVersionUID = 1L;

    private final AgenceDAO agenceDAO = new AgencesDAOImpl();
    
    @Override
    public List<Agences> findAll() {
        System.out.println("DANS AgenceServiceImpl findAll");
        //throw new UnsupportedOperationException("Not supported yet."); //To change body of generated methods, choose Tools | Templates.
        List<Agences> agenceses = new ArrayList<>();
        try {   
            agenceses = agenceDAO.fidAll();}
          catch (Exception e) {
        }
        return agenceses;
        
        
    }

    @Override
    public ArrayList  fidAllCombo() {
        List<Agences> agenceses = new ArrayList<>();
        try {   
            agenceses = agenceDAO.fidAll();}
          catch (Exception e) {
        }
        return (ArrayList) agenceses;   
    }
    
}
