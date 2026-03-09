/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package bel.dao;

import org.hibernate.Query;
import org.hibernate.Session;

/**
 *
 * @author acer
 */
public class DAO {

    //public EntityManager em7;
    //public EntityManagerFactory emf7;
    //public EntityTransaction tx7;
    public Session session;
    public Query query;

    //Spring User Service is injected...
    //@ManagedProperty(value = "#{sessionFactory}")
    //SessionFactory sessionFactory;
    public DAO() {
        //Map<String, Object> applicationMap = FacesContext.getCurrentInstance().getExternalContext().getApplicationMap();
        //System.out.println("applicationMap=" + applicationMap);
        //System.out.println("SESS Factory=" + getSessionFactory().getCurrentSession().toString());
        //System.out.println("Cur session =" +  );

    }

    //@PersistenceContext(unitName = "jsf8PU")
    //private EntityManager em2;
    public void init() {
        //emf7 = Persistence.createEntityManagerFactory("jsf8PU");
        //if (em == null) {
        //em7 = emf7.createEntityManager();
        //tx7 = em7.getTransaction();
        //}
        //tx.begin();
    }

    public void close() {
        // em7.close();
        //emf7.close();
    }

    public Session getSession() {
        if (session == null || !session.isOpen()) {
            session = Autres.HibernateUtil.getSessionFactory().openSession();
            System.out.println("BONNE SESSION HIBER");
        }
        return session;
    }

}
