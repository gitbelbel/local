/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.daoImpl;

import bel.dao.DAO;
import bel.dao.InstanceDAO;
import java.util.List;
import bel.jpa.Instances;

/**
 *
 * @author Administrateur
 */
public class InstanceDAOImpl extends DAO implements InstanceDAO{
    DAO dao = new DAO();

    @Override
    public List<Instances> findAll() {
        session = getSession();
        session.beginTransaction();
        query = session.createQuery("select m from Instances m");
        //session.close();
        List<Instances> list = query.list();
        return list;
    }
    
    
}
