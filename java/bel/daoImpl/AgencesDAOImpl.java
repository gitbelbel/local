/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.daoImpl;

import be.utils.ConnectionUtil;
import bel.dao.AgenceDAO;
import bel.dao.DAO;
import bel.jpa.Agences;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;


/**
 *
 * @author Administrateur
 */
public class AgencesDAOImpl extends DAO implements AgenceDAO{
          private static final long serialVersionUID = 1L;

    DAO dao = new DAO();
    //Session session3 = Autres.HibernateUtil.getSessionFactory().openSession();
    
    //@Override
    public List<Agences> fidAll2() {
         try {
            List<Agences> impList = new ArrayList<>();
            Connection con =   ConnectionUtil.getNewConnection();
            System.out.println("CONNECTION = " + con.toString());
            //PreparedStatement ps = con.prepareStatement("select  id, name from agences");
            PreparedStatement ps = con.prepareStatement("select id, name from agences where region_id=5");
            ResultSet rs = ps.executeQuery();
            
              // public Agences(Integer id, int codeAgence, String name, int categId, int liaisonId, int poleId, int axeId, int statutagenceId, Date created, Date modified, int createdBy, int modifiedBy, boolean deleted) {          
//Agences(Integer id, int codeAgence, String name, int categId, int liaisonId, int poleId, int axeId, int statutagenceId, Date created, Date modified, int createdBy, int modifiedBy, boolean deleted) 
            while (rs.next()){
                int id = rs.getInt(1);
                String name = rs.getString(2);
                int region_id = 10;
                //Agences agences = new Agences(id, region_id, name);
                Agences agences = new Agences( );
                
                impList.add(agences);
                //System.out.println("ADRESSE = " + name);
            }
            return impList;      
        } catch (SQLException ex) {
            Logger.getLogger(AgencesDAOImpl.class.getName()).log(Level.SEVERE, null, ex);
        }
        return null;
        
    }
    
     @Override
     public List<Agences> fidAll() {
        System.out.println("DANS AgenceDAOImpl findAll ********************");
        session = getSession();
        int  region_id=4;
        //query.setString("region_id", String.valueOf(region_id));
        query = session.createQuery("select m from Agences m WHERE m.regions.id=:region_id ");
        query.setString("region_id", String.valueOf(region_id));
        //query = session.createQuery("select m from Agences m WHERE m.regions.id =:region_id=4  ORDER BY m.name");
        //session.getTransaction().commit();
         //session.close();
        System.out.println("QUERY = " + query.list().size());
        return (List<Agences>) query.list();
        
    }

     
     
    @Override
    public ArrayList fidAllCombo() {
        session = getSession();
        int  region_id=2;
        query = session.createQuery("select m from Agences m WHERE m.regions.id=:region_id ");
        query.setString("region_id", String.valueOf(region_id));
        System.out.println("QUERY = " + query.list().size());
        return (ArrayList) query.list();    }
    
}
