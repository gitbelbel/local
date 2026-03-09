/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.daoImpl;

import bel.dao.DAO;
import bel.dao.UserDAO;
import bel.jpa.Agences;
import java.util.List;

/**
 *
 * @author Administrateur
 */
public class UserDAOImpl extends DAO implements UserDAO{

    @Override
    public List<Agences> fidAll() {
        throw new UnsupportedOperationException("Not supported yet."); //To change body of generated methods, choose Tools | Templates.
    }
    
}
